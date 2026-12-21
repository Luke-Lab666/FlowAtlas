// 反馈闭环（第 9 条）：浏览器内分析 Surge 请求记录，找出走 FINAL 的域名并按分类标准给出归属判断。
// 只在本机运行：不发送任何网络请求，不上传记录。判断规则与 tools/feedback.py 保持一致。
const FlowFeedback = (() => {
  const SECOND_LEVEL = new Set(['co.uk','org.uk','ac.uk','gov.uk','com.cn','net.cn','org.cn','gov.cn','edu.cn',
    'com.hk','com.tw','org.tw','co.jp','ne.jp','or.jp','co.kr','or.kr','com.au','net.au','org.au','com.sg','com.my',
    'co.in','co.id','co.th','com.br','com.mx','com.ar','co.nz','com.tr','com.vn','com.ph','co.za']);
  const THIRD_PARTY = ['akamai','akamaiedge','akamaihd','akamaized','edgesuite','edgekey','cloudfront','fastly',
    'cloudflare','azureedge','trafficmanager','amazonaws','googleapis','gstatic','googleusercontent','jsdelivr','unpkg',
    'cdnjs','doubleclick','googletagmanager','google-analytics','sentry','segment','mixpanel','appsflyer','adjust',
    'branch','onetrust','cookielaw','qcloud','myqcloud','aliyuncs','kunlun','alicdn','bdstatic','bcebos','wscdns',
    'chinacache','ksyun'];

  const isIPv4 = s => /^(\d{1,3}\.){3}\d{1,3}$/.test(s) && s.split('.').every(n => +n < 256);
  const isIP = s => isIPv4(s) || (s.includes(':') && /^[0-9a-f:.]+$/i.test(s));

  function registrable(host) {
    const p = host.split('.');
    if (p.length >= 3 && SECOND_LEVEL.has(p.slice(-2).join('.'))) return p.slice(-3).join('.');
    return p.slice(-2).join('.');
  }

  function host(value) {
    let t = String(value || '').trim();
    if (!t) return '';
    if (t.includes('://')) { try { t = new URL(t).hostname; } catch { return ''; } }
    else if (t.startsWith('[') && t.includes(']')) t = t.slice(1, t.indexOf(']'));
    else if ((t.match(/:/g) || []).length === 1) { const [h, port] = t.split(':'); if (/^\d+$/.test(port)) t = h; }
    t = t.replace(/\.$/, '').toLowerCase();
    return /^[a-z0-9.:-]+$/.test(t) && t.length <= 253 ? t : '';
  }

  function splitCSV(line) {
    const out = []; let f = '', q = false;
    for (let i = 0; i < line.length; i++) {
      const c = line[i];
      if (q && c === '"' && line[i + 1] === '"') { f += c; i++; }
      else if (c === '"') q = !q;
      else if (!q && c === ',') { out.push(f.trim()); f = ''; }
      else f += c;
    }
    return [...out, f.trim()];
  }

  // 返回 [{host, rule, app}]
  function parse(raw) {
    const text = String(raw || '').replace(/^\uFEFF/, '').trim();
    const rows = [];
    if (!text) return rows;
    const add = item => {
      if (typeof item === 'string') item = {host: item};
      if (!item || typeof item !== 'object') return;
      const o = Object.fromEntries(Object.entries(item).map(([k, v]) => [k.toLowerCase(), v]));
      const h = host(o.remotehost || o.hostname || o.host || o.domain || o.url);
      if (!h) return;
      const app = String(o.processpath || o.process || o.app || '').split(/[\\/]/).pop();
      rows.push({host: h, rule: String(o.rule || ''), app});
    };
    if (/^#\d+\s+\[.*?\]\s+<.*?>\s+/m.test(text)) {
      for (const line of text.split(/\r?\n/)) {
        const m = line.match(/^#\d+\s+\[.*?\]\s+<.*?>\s+\S+\s+(\S+)/);
        if (m) add(m[1]);
      }
      return rows;
    }
    if (/^[\[{]/.test(text)) {
      let v;
      try { v = JSON.parse(text); }
      catch { v = text.split(/\r?\n/).filter(s => s.trim()).map(s => JSON.parse(s)); }
      const items = Array.isArray(v) ? v : (Array.isArray(v.requests) ? v.requests : [v]);
      items.forEach(add);
      return rows;
    }
    const lines = text.split(/\r?\n/);
    const cols = splitCSV(lines[0]).map(s => s.toLowerCase());
    const csv = cols.some(c => ['hostname', 'host', 'remotehost', 'domain', 'url'].includes(c));
    for (const line of lines.slice(csv ? 1 : 0)) {
      if (!line.trim() || /^[#;]/.test(line.trim())) continue;
      if (csv) { const v = splitCSV(line); add(Object.fromEntries(cols.map((c, i) => [c, v[i]]))); }
      else add(line.trim().split(/\s+/)[0].replace(/:$/, ''));
    }
    return rows;
  }

  function library(services, shared) {
    const exact = new Map(), suffix = new Map(), nets = [], byRoot = new Map(), names = new Map();
    for (const s of [...services, ...shared]) {
      names.set(s.id, s.name);
      for (const [rule] of s.rules) {
        const [kind, value] = rule.split(',');
        if (kind === 'DOMAIN') exact.set(value, s.id);
        else if (kind === 'DOMAIN-SUFFIX') suffix.set(value, s.id);
        else { nets.push([value, s.id]); continue; }
        const r = registrable(value);
        if (!byRoot.has(r)) byRoot.set(r, new Set());
        byRoot.get(r).add(s.id);
      }
    }
    return {exact, suffix, nets, byRoot, names};
  }

  function ip4(s) { return s.split('.').reduce((a, n) => a * 256 + +n, 0); }
  function ip6(s) {
    if (!s.includes(':')) return null;
    let addr = s.toLowerCase();
    if (addr.includes('.')) {
      const idx = addr.lastIndexOf(':');
      const v4 = addr.slice(idx + 1);
      if (!isIPv4(v4)) return null;
      const n = ip4(v4);
      addr = addr.slice(0, idx + 1) + ((n >>> 16) & 0xffff).toString(16) + ':' + (n & 0xffff).toString(16);
    }
    const halves = addr.split('::');
    if (halves.length > 2) return null;
    const left = halves[0] ? halves[0].split(':') : [];
    const right = halves.length === 2 && halves[1] ? halves[1].split(':') : [];
    const missing = 8 - left.length - right.length;
    if ((halves.length === 1 && missing !== 0) || missing < 0) return null;
    const parts = [...left, ...Array(missing).fill('0'), ...right];
    if (parts.length !== 8 || parts.some(p => !/^[0-9a-f]{1,4}$/.test(p))) return null;
    return parts.reduce((acc, p) => (acc << 16n) | BigInt(parseInt(p, 16)), 0n);
  }
  function inNet(addr, cidr) {
    const [base, bitsStr] = cidr.split('/');
    const bits = +bitsStr;
    if (isIPv4(addr) && isIPv4(base)) {
      if (bits < 0 || bits > 32) return false;
      const size = 2 ** (32 - bits);
      return Math.floor(ip4(addr) / size) === Math.floor(ip4(base) / size);
    }
    if (addr.includes(':') && base.includes(':')) {
      if (bits < 0 || bits > 128) return false;
      const a = ip6(addr), b = ip6(base);
      if (a === null || b === null) return false;
      const shift = BigInt(128 - bits);
      return (a >> shift) === (b >> shift);
    }
    return false;
  }

  function match(lib, target) {
    if (isIP(target)) { const hit = lib.nets.find(([n]) => inNet(target, n)); return hit ? hit[1] : null; }
    if (lib.exact.has(target)) return lib.exact.get(target);
    const p = target.split('.');
    for (let i = 0; i < p.length - 1; i++) { const s = p.slice(i).join('.'); if (lib.suffix.has(s)) return lib.suffix.get(s); }
    return null;
  }

  function judge(lib, h) {
    if (isIP(h)) return {kind: 'IP', owner: '', note: '直连 IP：只有服务商公布的官方网段才收录（带 no-resolve）'};
    const root = registrable(h);
    const labels = new Set(h.replace(/-/g, '.').split('.'));
    if (THIRD_PARTY.some(t => labels.has(t) || root.startsWith(t + '.')))
      return {kind: '第三方', owner: '', note: '第三方 CDN/统计/推送域名：查明实际使用它的服务后归入该服务并标注作用（第 2 条②）'};
    const owners = [...(lib.byRoot.get(root) || [])].filter(s => !s.startsWith('@')).sort();
    if (owners.length === 1)
      return {kind: '同主域', owner: owners[0], note: `与 ${owners[0]}（${lib.names.get(owners[0])}）同一主域：核实属于该服务后补入（第 2 条①）`};
    if (owners.length > 1)
      return {kind: '同主域多服务', owner: owners.slice(0, 4).join(' / '), note: '主域下有多份主库：按主机实际用途归入其一；多个服务共用则进共享源（第 2 条③）'};
    return {kind: '新服务', owner: '', note: '本库没有该主域：若有独立入口（App 或网址）则新建主库，否则并入所属服务（第 1 条）'};
  }

  function analyse(records, lib) {
    const finalKnown = records.some(r => r.rule);
    const counts = new Map(), apps = new Map();
    for (const r of records) {
      if (finalKnown ? r.rule.trim().toUpperCase() !== 'FINAL' : match(lib, r.host)) continue;
      counts.set(r.host, (counts.get(r.host) || 0) + 1);
      if (!apps.has(r.host)) apps.set(r.host, new Map());
      if (r.app) apps.get(r.host).set(r.app, (apps.get(r.host).get(r.app) || 0) + 1);
    }
    const rows = [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).map(([h, n]) => ({
      host: h, count: n, matched: match(lib, h), ...judge(lib, h),
      apps: [...apps.get(h)].sort((a, b) => b[1] - a[1]).slice(0, 3).map(x => x[0]),
    }));
    return {finalKnown, rows};
  }

  function markdown(result, source) {
    const basis = result.finalKnown ? 'Surge 记录中规则为 FINAL 的请求' : '记录未含规则列，按「未被 FlowAtlas 任一规则命中」统计';
    const out = ['# FlowAtlas 缺失清单', '', `来源：${source}（${basis}）。按次数排序；建议只供判断，收录前须在 sources/ 写明依据。`, '',
      '| 次数 | 主机 | 判断 | 建议归属 | 说明 | 应用 |', '| ---: | --- | --- | --- | --- | --- |'];
    for (const r of result.rows) {
      const extra = r.matched ? `（本库已由 ${r.matched} 命中，FINAL 可能因规则顺序或未订阅）` : '';
      out.push(`| ${r.count} | \`${r.host}\` | ${r.kind} | ${r.owner} | ${r.note}${extra} | ${r.apps.join('、')} |`);
    }
    return out.join('\n') + '\n';
  }

  return {parse, library, analyse, markdown, match, registrable};
})();
if (typeof module !== 'undefined') module.exports = FlowFeedback;
