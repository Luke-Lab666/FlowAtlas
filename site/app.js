// FlowAtlas Pages：全局搜索、复制引用、新手推荐、场景、地区 IP、反馈。数据由 tools/build_pages.py 生成。
(() => {
  const $ = s => document.querySelector(s);
  const el = (tag, attrs = {}, ...kids) => {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (v == null || v === false) continue;
      if (k === 'class') n.className = v; else if (k.startsWith('on')) n.addEventListener(k.slice(2), v);
      else n.setAttribute(k, v === true ? '' : v);
    }
    for (const k of kids.flat()) if (k != null && k !== false) n.append(k.nodeType ? k : String(k));
    return n;
  };
  const script = document.currentScript;
  let A = null, lib = null, lastResult = null;

  // ---------------------------------------------------------------- 复制
  function toast(msg) {
    const t = $('#toast'); t.textContent = msg; t.classList.add('show');
    clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('show'), 1800);
  }
  async function copy(text, label) {
    try { await navigator.clipboard.writeText(text); }
    catch {
      const ta = el('textarea', {style: 'position:fixed;opacity:0'}); ta.value = text; document.body.append(ta);
      ta.select(); document.execCommand('copy'); ta.remove();
    }
    toast(`已复制${label ? '：' + label : ''}`);
  }
  const url = rel => A.meta.base + rel.split('/').map(encodeURIComponent).join('/');
  const policy = region => (region === 'cn' ? $('#policyDirect').value : $('#policyProxy').value).trim() || (region === 'cn' ? 'DIRECT' : 'Proxy');
  const refLine = (kind, rel, pol, extra = '') => `${kind},${url(rel)},${pol}${extra}`;

  function copyButtons(item, region, extra = '') {
    const box = el('div', {class: 'copies'});
    if (item.domainset) box.append(el('button', {class: 'btn copy', title: '纯域名格式，更省内存',
      onclick: () => copy(refLine('DOMAIN-SET', item.domainset, policy(region), extra), 'DOMAIN-SET 引用')},
      el('span', {class: 'tag ds'}, 'DOMAIN-SET'), ' 复制引用'));
    box.append(el('button', {class: 'btn copy', title: item.domainset ? '规则行格式' : '含 IP，只能用 RULE-SET',
      onclick: () => copy(refLine('RULE-SET', item.ruleset, policy(region), extra), 'RULE-SET 引用')},
      el('span', {class: 'tag rs'}, 'RULE-SET'), ' 复制引用'));
    return box;
  }

  // ---------------------------------------------------------------- 服务卡片
  const roleOrder = ['入口', '官方域名（含子域）', '业务主机', '接口', '账号登录', '推送', '下载更新', '统计遥测', '静态资源/CDN', '第三方 CDN/托管', '服务 IP'];
  function card(s, hit) {
    const isShared = s.id.startsWith('@');
    const scene = isShared ? '共享源' : (s.scene || '不进场景');
    const head = el('div', {class: 'card-head'},
      el('h3', {}, s.name), el('code', {class: 'sid'}, s.id),
      el('span', {class: `badge ${s.region === 'cn' ? 'cn' : ''}`}, scene));
    const meta = el('p', {class: 'meta'},
      s.entry ? ['入口 ', el('span', {class: 'mono'}, s.entry), ' · '] : (isShared ? '' : '系统级，无独立入口 · '),
      `${s.rules.length} 条规则 · 更新 ${s.updated}`);
    const roles = el('p', {class: 'roles', 'aria-label': '覆盖作用'},
      ...roleOrder.filter(r => s.roles?.[r]).map(r => el('span', {class: 'chip'}, `${r} ${s.roles[r]}`)));
    const body = [head, meta];
    if (s.roles) body.push(roles);
    if (hit) body.push(el('p', {class: 'hit'}, '命中：', el('code', {}, hit[0]), ` · ${hit[1]}`));
    if (isShared) body.push(el('p', {class: 'meta'}, `共用者 ${s.users.length} 个：${s.users.join('、')}`));
    if (s.shared?.length) body.push(el('p', {class: 'meta'}, '还用到共享源 ', ...s.shared.map(x => el('a', {href: '#s=' + encodeURIComponent(x)}, x + ' ')),
      '（被多个场景共用的共享源需单独引用）'));
    if (s.notes?.length) body.push(el('details', {class: 'notes'}, el('summary', {}, `标注 ${s.notes.length} 条`), el('ul', {}, ...s.notes.map(n => el('li', {}, n)))));
    if (s.coverage?.length) body.push(el('p', {class: 'meta'}, '上游对照：', s.coverage.map(c => `${c.upstream}:${c.list} ${c.covered}%`).join(' · ')));
    body.push(copyButtons(s, s.region));
    for (const sub of s.subsets || []) body.push(el('div', {class: 'subset'},
      el('p', {}, el('strong', {}, `细分：${sub.name}`), ` · ${sub.count} 条 · 需排在主库之前`), copyButtons(sub, s.region)));
    const list = el('details', {class: 'rules'}, el('summary', {}, '查看全部规则与作用'),
      el('table', {}, el('tbody', {}, ...s.rules.map(([r, role]) => el('tr', {}, el('td', {class: 'mono'}, r), el('td', {}, role))))));
    body.push(list);
    return el('article', {class: 'card', id: 'card-' + s.id}, ...body);
  }

  // ---------------------------------------------------------------- 搜索
  function domainOwner(q) {
    const h = q.replace(/^[a-z]+:\/\//, '').split(/[/?#]/)[0].replace(/:\d+$/, '').replace(/^\./, '');
    if (!/^[a-z0-9.-]+\.[a-z]{2,}$|^[\d.]+$|^[0-9a-f:]+$/i.test(h)) return null;
    const sid = FlowFeedback.match(lib, h);
    if (!sid) return {host: h};
    const s = byId.get(sid);
    const rule = s.rules.find(([r]) => {
      const [k, v] = r.split(',');
      return k === 'DOMAIN' ? v === h : k === 'DOMAIN-SUFFIX' ? (h === v || h.endsWith('.' + v)) : true;
    });
    return {host: h, s, rule};
  }
  let byId = new Map(), all = [];
  function search() {
    const q = $('#q').value.trim().toLowerCase();
    const box = $('#results'); box.replaceChildren();
    const info = $('#resultInfo');
    if (!q) {
      info.textContent = `共 ${A.meta.counts.services} 份主库、${A.meta.counts.shared} 份共享源、${A.meta.counts.rules} 条规则。输入服务名或域名开始搜索；也可以先看「新手推荐」。`;
      return;
    }
    const out = [];
    const owner = domainOwner(q);
    if (owner?.s) out.push([owner.s, owner.rule, 0]);
    for (const s of all) {
      if (owner?.s === s) continue;
      const name = s.name.toLowerCase(), id = s.id.toLowerCase();
      let score = name === q || id.endsWith('/' + q) ? 1 : name.startsWith(q) ? 2 : (name.includes(q) || id.includes(q) || (s.entry || '').includes(q)) ? 3 : 0;
      let hit = null;
      if (!score) { hit = s.rules.find(([r]) => r.split(',')[1]?.includes(q)); if (hit) score = 4; }
      if (score) out.push([s, hit, score]);
    }
    out.sort((a, b) => a[2] - b[2] || a[0].name.localeCompare(b[0].name, 'zh'));
    if (owner && !owner.s) info.textContent = `${owner.host} 没有被任何主库命中（会走 FINAL）。可以到「反馈」页按标准判断归属。`;
    else info.textContent = `找到 ${out.length} 个结果${out.length > 60 ? '，显示前 60 个' : ''}`;
    box.append(...out.slice(0, 60).map(([s, hit]) => card(s, hit)));
  }

  // ---------------------------------------------------------------- 新手推荐 / 场景 / 地区
  function starter() {
    const P = $('#policyProxy').value.trim() || 'Proxy', D = $('#policyDirect').value.trim() || 'DIRECT';
    const lines = ['# FlowAtlas 新手推荐组合（按推荐顺序）'];
    for (const sc of A.scenes) {
      if (!sc.ruleset) continue;
      const pol = sc.name === '国内直连' ? D : P;
      lines.push(`# ${sc.name}（${sc.services} 份主库）`);
      lines.push(sc.domainset ? refLine('DOMAIN-SET', sc.domainset, pol) : refLine('RULE-SET', sc.ruleset, pol));
    }
    lines.push('# 地区 IP：放在末尾，带 no-resolve');
    lines.push(refLine('RULE-SET', 'Regions/APNIC/CN.list', D, ',no-resolve'));
    lines.push(`FINAL,${P},dns-failed`);
    $('#starterCode').textContent = lines.join('\n');
    const skipped = A.scenes.filter(s => !s.ruleset && s.name !== '地区 IP');
    $('#starterNotes').replaceChildren(
      el('li', {}, '广告拦截：', skipped.map(s => s.note).join('；')),
      el('li', {}, 'DNS、NTP、测速、VPN 类主库不进任何场景（E-05）。需要时在「搜索」里找到后单独复制，放在场景聚合前面。'),
      el('li', {}, '被多个场景共用的共享源（例如 Google、Apple 共用资源）不在场景聚合里，需要时单独引用，放在场景聚合前面。'));
  }
  function scenes() {
    $('#sceneList').replaceChildren(...A.scenes.map(sc => el('article', {class: 'card'},
      el('div', {class: 'card-head'}, el('span', {class: 'order'}, sc.order), el('h3', {}, sc.name)),
      sc.ruleset ? [el('p', {class: 'meta'}, `${sc.services} 份主库 · ${sc.rules} 条规则${sc.domainset ? '' : ' · 含 IP'}`),
        sc.shared?.length ? el('p', {class: 'meta'}, `含仅本场景使用的共享源 ${sc.shared.length} 份`) : null,
        copyButtons(sc, sc.name === '国内直连' ? 'cn' : 'global')]
        : el('p', {class: 'meta'}, sc.note))));
  }
  function regions() {
    $('#regionList').replaceChildren(...A.regions.map(r => el('article', {class: 'card'},
      el('div', {class: 'card-head'}, el('h3', {}, r.name), el('code', {class: 'sid'}, r.cc)),
      ...r.files.map(f => el('div', {class: 'region-row'}, el('span', {class: 'mono'}, f.path.split('/').pop()),
        el('span', {class: 'meta'}, `${f.prefixes.toLocaleString()} 段`),
        el('button', {class: 'btn copy', onclick: () => copy(refLine('RULE-SET', f.path, r.cc === 'CN' ? policy('cn') : policy('global'), ',no-resolve'), 'RULE-SET 引用')},
          el('span', {class: 'tag rs'}, 'RULE-SET'), ' 复制引用'))))));
  }

  // ---------------------------------------------------------------- 反馈
  function analyse() {
    let records;
    try { records = FlowFeedback.parse($('#traceInput').value); }
    catch { $('#feedbackInfo').textContent = '无法解析这段记录，请检查格式。'; return; }
    lastResult = FlowFeedback.analyse(records, lib);
    const rows = lastResult.rows;
    $('#feedbackInfo').textContent = `共 ${records.length} 条请求；${lastResult.finalKnown ? '走 FINAL 的' : '未被命中的'}主机 ${rows.length} 个，合计 ${rows.reduce((a, r) => a + r.count, 0)} 次。`;
    const tb = $('#feedbackTable tbody');
    tb.replaceChildren(...rows.slice(0, 500).map(r => el('tr', {},
      el('td', {}, r.count), el('td', {class: 'mono'}, r.host), el('td', {}, r.kind),
      el('td', {}, r.owner ? el('a', {href: '#s=' + encodeURIComponent(r.owner.split(' / ')[0])}, r.owner) : ''),
      el('td', {}, r.note + (r.matched ? `（本库已由 ${r.matched} 命中，检查规则顺序或是否已订阅）` : '')))));
    $('#feedbackTable').hidden = !rows.length;
    $('#copyMissing').disabled = !rows.length;
  }

  // ---------------------------------------------------------------- 路由
  function route() {
    const h = decodeURIComponent(location.hash.slice(1));
    if (h.startsWith('s=')) { $('#q').value = h.slice(2); show('search'); search(); return; }
    show(['starter', 'scenes', 'regions', 'feedback', 'help'].includes(h) ? h : 'search');
  }
  function show(tab) {
    document.querySelectorAll('.tab').forEach(t => { t.hidden = t.id !== 'tab-' + tab; });
    document.querySelectorAll('.tabs a').forEach(a => a.setAttribute('aria-current', a.dataset.tab === tab ? 'page' : 'false'));
  }

  async function init() {
    const res = await fetch(script.dataset.src);
    A = await res.json();
    all = [...A.services, ...A.shared];
    byId = new Map(all.map(s => [s.id, s]));
    lib = FlowFeedback.library(A.services, A.shared);
    const m = A.meta;
    $('#release').textContent = `${m.version} · 更新于 ${m.date} · ${m.counts.services} 份主库 · ${m.counts.rules} 条规则`;
    $('#legacyNote').textContent = `v3.0.0 及以前发布的 ${m.counts.legacy} 个旧地址（Surge/、Specific/、Bundles/、Regions/）全部保留，命中内容与旧版一致，可以继续使用；新配置建议改用本页复制的新地址。`;
    $('#q').addEventListener('input', () => { if (location.hash && !location.hash.startsWith('#search')) history.replaceState(null, '', '#search'); show('search'); search(); });
    for (const id of ['#policyProxy', '#policyDirect']) $(id).addEventListener('input', starter);
    document.addEventListener('click', e => {
      const b = e.target.closest('[data-copy-target]');
      if (b) copy($('#' + b.dataset.copyTarget).textContent, '全套规则');
    });
    $('#analyse').addEventListener('click', analyse);
    $('#clearTrace').addEventListener('click', () => { $('#traceInput').value = ''; $('#feedbackTable').hidden = true; $('#feedbackInfo').textContent = ''; $('#copyMissing').disabled = true; });
    $('#copyMissing').addEventListener('click', () => lastResult && copy(FlowFeedback.markdown(lastResult, 'Surge 请求记录'), '缺失清单'));
    const load = file => file && file.text().then(t => { $('#traceInput').value = t; analyse(); });
    $('#traceFile').addEventListener('change', e => load(e.target.files[0]));
    const drop = $('#drop');
    drop.addEventListener('dragover', e => { e.preventDefault(); drop.classList.add('over'); });
    drop.addEventListener('dragleave', () => drop.classList.remove('over'));
    drop.addEventListener('drop', e => { e.preventDefault(); drop.classList.remove('over'); load(e.dataTransfer.files[0]); });
    window.addEventListener('hashchange', route);
    starter(); scenes(); regions(); search(); route();
  }
  init().catch(err => { $('#release').textContent = '数据加载失败：' + err.message; });
})();
