// Pure local policy evaluation shared by the web UI and tools/replay.cjs.
// External references are matched against the catalog. Never fetch user-provided URLs.
const atlasReplay = (() => {
  function splitCSV(line) {
    const result = [];
    let field = '', quote = '';
    for (let i = 0; i < line.length; i++) {
      const c = line[i];
      if (quote && c === quote && line[i + 1] === quote) { field += c; i++; }
      else if (quote && c === quote) quote = '';
      else if (!quote && (c === '"' || c === "'") && !field.trim()) quote = c;
      else if (!quote && c === ',') { result.push(field.trim()); field = ''; }
      else field += c;
    }
    if (quote) return [];
    return [...result, field.trim()];
  }

  function target(value) {
    if (typeof value !== 'string') return '';
    const raw = value.trim();
    if (!raw || raw.length > 8192 || !ruleMatcher.isTarget(raw)) return '';
    return ruleMatcher.normalize(raw);
  }

  function traces(raw) {
    const text = raw.trim();
    if (!text) return [];
    const rows = [];
    function add(item) {
      if (typeof item === 'string') item = {host: item};
      if (!item || typeof item !== 'object') return;
      const lower = Object.fromEntries(Object.entries(item).map(([k,v]) => [k.toLowerCase(),v]));
      const host = target(lower.remotehost || lower.hostname || lower.host || lower.domain || lower.url);
      if (host) rows.push({host, observed:String(lower.policyname || lower.policy || '').slice(0,150)});
    }
    if (/^#\d+\s+\[.*?\]\s+<.*?>\s+/m.test(text)) {
      for (const line of text.split(/\r?\n/)) {
        const entry = line.match(/^#\d+\s+\[.*?\]\s+<.*?>\s+\S+\s+(\S+)/);
        if (entry) add(entry[1]);
      }
    } else if (/^(?:\{|\[\s*["{\]])/.test(text)) {
      let value;
      try { value = JSON.parse(text); }
      catch { value = text.split(/\r?\n/).filter(x => x.trim()).map(x => JSON.parse(x)); }
      const items = Array.isArray(value) ? value : value?.requests || [value];
      if (!Array.isArray(items)) throw new Error('Invalid request array');
      items.forEach(add);
    } else {
      const lines = text.split(/\r?\n/);
      const aggregated = lines.some(s=>/^\S+:$/.test(s) && !s.endsWith('::'));
      const cols = splitCSV(lines[0]).map(s => s.toLowerCase());
      const csv = cols.some(c => ['hostname','host','remotehost','domain','url'].includes(c));
      for (const line of lines.slice(csv ? 1 : 0)) {
        if (!line.trim() || /^[#;]/.test(line.trim())) continue;
        if (!csv) {
          if (aggregated && /^\s/.test(line)) continue;
          const entry = line.trim().split(/\s+/)[0];
          add(entry.endsWith(':') && !entry.endsWith('::') ? entry.slice(0,-1) : entry);
          continue;
        }
        const values = splitCSV(line);
        add(Object.fromEntries(cols.map((c,i) => [c,values[i]])));
      }
    }
    return rows;
  }

  function resolve(url, library) {
    let u;
    try { u = new URL(url); } catch { return null; }
    if (u.protocol !== 'https:' || u.username || u.password || u.port ||
        u.search || u.hash || url.includes('\\')) return null;
    let file = '', ref = 'main';
    if (u.host === 'luke-lab666.github.io' && u.pathname.startsWith('/FlowAtlas/lists/')) {
      file = u.pathname.slice('/FlowAtlas/lists/'.length);
    } else if (u.host === 'raw.githubusercontent.com') {
      const match = u.pathname.match(/^\/luke-lab666\/FlowAtlas\/(main|v\d+\.\d+\.\d+|[a-f0-9]{7,40})\/(.+)$/i);
      if (match) [,ref,file] = match;
    }
    if (!file) return null;
    try { file = decodeURIComponent(file); } catch { return null; }
    const ds = file.startsWith('Bundles/DomainSet/');
    const id = ds ? file.replace('Bundles/DomainSet/','Bundles/RuleSet/') : file;
    const item = library.get(id);
    if (!item || (ds && !item.hasDomainSet)) return null;
    return {item, ref, kind:ds ? 'DOMAIN-SET' : 'RULE-SET'};
  }

  function rewind(item, snapshot) {
    const delta = snapshot?.changes[item.id];
    if (!delta) return item;
    if (delta.status === 'added') return null;
    const newer = new Set(delta.plus);
    const rules = (item.fullRules || item.rules).filter(r => !newer.has(r)).concat(delta.minus);
    return {...item, rules, fullRules:rules, count:rules.length};
  }

  function parse(text, library, snapshot, options = {}) {
    const lines = text.replace(/^\uFEFF/, '').split(/\r?\n/);
    const header = /^\s*\[([^\]]+)\](?:\s*(?:#|;|\/\/).*)?\s*$/;
    const section = lines.some(line => header.test(line));
    let active = !section, inRule = false, changed = 0;
    const rules = [], unknown = [], notes = [], out = [];
    lines.forEach((raw, i) => {
      const heading = raw.match(header);
      if (heading) { active = heading[1].trim().toLowerCase() === 'rule'; inRule ||= active; return; }
      if (!active) return;
      out.push(raw);
      const line = raw.trim().replace(/\s+\/\/.*$/, '').trim();
      const n = i+1;
      const skip = reason => unknown.push({line:n,reason});
      if (!line || /^(?:#(?!\!include)|;|\/\/)/i.test(line)) return;
      const fields = splitCSV(line);
      const [type='', value='', policy='', ...flags] = fields;
      const kind = type.toUpperCase();
      const add = (label, entries, via=policy) => rules.push({line:n, label, entries, policy:via});
      if (kind === 'RULE-SET' || kind === 'DOMAIN-SET') {
        const source = resolve(value, library);
        if (!source || !policy) return skip('外部列表、内置规则或策略缺失');
        if (kind !== source.kind) return skip('订阅地址与规则格式不符');
        let version = snapshot;
        if (source.ref !== 'main') {
          version = options.history?.find(v => v.commit.startsWith(source.ref) || v.version === source.ref);
          if (!version && !options.commit?.startsWith(source.ref)) return skip('未加载该固定版本');
        }
        const item = rewind(source.item, version);
        if (!item) return skip('此版本尚无该规则');
        if (flags.some(f => !/^(?:no-resolve|extended-matching|update-interval=-?\d+)$/i.test(f))) {
          return skip('含未支持的选项');
        }
        if (flags.some(f => f.toLowerCase() === 'extended-matching')) notes.push(n);
        add(item.id, item.fullRules || item.rules);
        if (options.origin && (source.ref === 'main' || options.upgradePinned)) {
          const original = source.item;
          let next = source.kind === 'DOMAIN-SET' ? original.domainSetUrl : original.rawUrl;
          if (options.origin === 'pages') next = source.kind === 'DOMAIN-SET' ? original.domainSetMirrorUrl : original.mirrorUrl;
          if (options.origin === 'pin') {
            if (!/^[a-f0-9]{40}$/.test(options.commit || '')) throw new Error('No commit');
            next = next.replace('/main/', '/' + options.commit + '/');
          }
          if (next !== value) {
            out[out.length-1] = raw.replace(value, () => next);
            changed++;
          }
        }
        return;
      }
      if (kind === 'FINAL' && value && fields.length === 2) return add('FINAL', null, value);
      if (['DOMAIN','DOMAIN-SUFFIX','IP-CIDR','IP-CIDR6'].includes(kind) && policy) {
        if (flags.some(f => !['no-resolve','extended-matching'].includes(f.toLowerCase()))) return skip('含未支持的选项');
        if (flags.some(f => f.toLowerCase() === 'extended-matching')) notes.push(n);
        const literal = kind + ',' + value.toLowerCase();
        if (planRules.compare(literal, {owner:()=>0}).total !== 1) return skip('目标格式有误');
        return add(kind, [literal]);
      }
      if (kind === 'DOMAIN-KEYWORD' && policy && value && !flags.length) return add(kind,[kind+','+value.toLowerCase()]);
      skip('未模拟的协议、条件或指令');
    });
    if (section && !inRule) throw new Error('Missing Rule section');
    return {rules, unknown, notes, changed, text:out.join('\n'), section};
  }

  function selected(rows, snapshot) {
    return {rules:rows.flatMap(({item,policy},i) => {
      const source = rewind(item,snapshot);
      return source ? [{line:i+1, label:item.id, entries:source.fullRules || source.rules, policy:policy.trim()}] : [];
    }), unknown:[], notes:[]};
  }

  // One index per plan. Keep the source line, including ties between
  // broad and narrow scopes. Longest-prefix routing is not Surge rule order.
  const compiled = new WeakMap();
  function compile(plan) {
    const exact = new Map(), suffix = new Map(), keywords = [], fallback = [];
    const ranges = {32:new Map(),128:new Map()};
    function put(map, key, hit) {
      if (!map.has(key)) map.set(key, []);
      map.get(key).push(hit);
    }
    for (const rule of plan.rules) {
      const record = {line:rule.line, source:rule.label, policy:rule.policy};
      if (!rule.entries) { fallback.push({...record,match:'FINAL'}); break; }
      for (const entry of rule.entries) {
        const [kind,value] = entry.split(',');
        const hit = {...record,match:entry};
        if (kind === 'DOMAIN') put(exact,value,hit);
        else if (kind === 'DOMAIN-SUFFIX') put(suffix,value,hit);
        else if (kind === 'DOMAIN-KEYWORD') keywords.push([value,hit]);
        else if (kind === 'IP-CIDR' || kind === 'IP-CIDR6') {
          const [base,n] = value.split('/');
          const addr = ruleMatcher.parseAddress(base);
          if (!addr) continue;
          const byShift = ranges[addr.bits], shift = BigInt(addr.bits-Number(n));
          if (!byShift.has(shift)) byShift.set(shift,new Map());
          put(byShift.get(shift),addr.value >> shift,hit);
        }
      }
    }
    const lookup = host => {
      const addr = ruleMatcher.parseAddress(host), results = [...fallback];
      if (addr) {
        for (const [shift,index] of ranges[addr.bits]) results.push(...(index.get(addr.value >> shift) || []));
      } else {
        results.push(...(exact.get(host) || []));
        for (let h=host;h;h=h.includes('.') ? h.slice(h.indexOf('.')+1) : '') results.push(...(suffix.get(h) || []));
        for (const [term,hit] of keywords) if (host.includes(term)) results.push(hit);
      }
      results.sort((a,b)=>a.line-b.line);
      const winner = results[0] || null;
      const next = results.find(x => x.line !== winner.line) || null;
      const uncertain = plan.unknown.some(x => !winner || x.line < winner.line);
      return {winner, next, uncertain};
    };
    compiled.set(plan,lookup);
    return lookup;
  }
  function evaluate(plan, host) {
    return (compiled.get(plan) || compile(plan))(host);
  }

  function replay(log, before, after) {
    const groups = new Map(), cache = new Map();
    const counts = {same:0,changed:0,added:0,lost:0,miss:0,unknown:0};
    for (const {host,observed} of log) {
      if (!cache.has(host)) cache.set(host,[before ? evaluate(before,host) : null,evaluate(after,host)]);
      const [a,b] = cache.get(host);
      const old = a ? a.winner?.policy : observed, now = b.winner?.policy;
      const status = a?.uncertain || b.uncertain || (!a && !observed) || (b.winner && !now)
        ? 'unknown' : !old ? (now ? 'added' : 'miss') : !now ? 'lost' : old === now ? 'same' : 'changed';
      counts[status]++;
      const k = JSON.stringify([host,observed]);
      if (!groups.has(k)) groups.set(k,{host,observed,before:a,after:b,status,count:0});
      groups.get(k).count++;
    }
    return {total:log.length, distinct:cache.size, counts, rows:[...groups.values()]};
  }
  return {splitCSV, traces, resolve, rewind, parse, selected, evaluate, replay};
})();
