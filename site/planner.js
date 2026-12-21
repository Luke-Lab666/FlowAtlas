// Coverage is directional. A host does not cover a suffix, even if their roots are equal.
const planRules = (() => {
  const parsed = new Map();
  function network(value) {
    const [base, prefix, tail] = value.split('/');
    const addr = ruleMatcher.parseAddress(base);
    if (!addr || tail !== undefined || !/^\d{1,3}$/.test(prefix) || +prefix > addr.bits) return null;
    const size = 1n << BigInt(addr.bits - Number(prefix));
    if (addr.value % size || (prefix.length > 1 && prefix.startsWith('0'))) return null;
    return { bits: addr.bits, start: addr.value, prefix: Number(prefix) };
  }

  function entries(item) {
    if (!parsed.has(item)) {
      parsed.set(item, (item.fullRules || item.rules).map(line => {
        const [kind, value] = line.split(',');
        return { kind, value, net: kind.startsWith('IP-') ? network(value) : null };
      }));
    }
    return parsed.get(item);
  }

  // Store the first owner of each prefix. Probe all containing prefixes, not just the longest.
  function coverage() {
    const exact = new Map(), suffix = new Map(), ranges = new Map();
    const lengths = {32: new Set(), 128: new Set()};
    const key = (bits, length, base) => bits + '/' + length + '/' + base;
    function add(item, position) {
      for (const {kind, value, net} of entries(item)) {
        const map = net ? ranges : kind === 'DOMAIN' ? exact : suffix;
        if (net) lengths[net.bits].add(net.prefix);
        const k = net ? key(net.bits, net.prefix, net.start) : value;
        if (!map.has(k)) map.set(k, position);
      }
    }
    function owner({kind, value, net}) {
      let first = Infinity;
      if (net) {
        for (const n of lengths[net.bits]) {
          if (n > net.prefix) continue;
          const shift = BigInt(net.bits - n);
          const p = ranges.get(key(net.bits, n, net.start >> shift << shift));
          if (p !== undefined) first = Math.min(first, p);
        }
      } else {
        if (kind === 'DOMAIN' && exact.has(value)) first = exact.get(value);
        for (let h = value; h; h = h.includes('.') ? h.slice(h.indexOf('.') + 1) : '') {
          if (suffix.has(h)) first = Math.min(first, suffix.get(h));
        }
      }
      return first;
    }
    return {add, owner};
  }

  function inspect(rows) {
    const index = coverage(), conflicts = [];
    rows.forEach(({item}, position) => {
      const seen = new Map();
      for (const entry of entries(item)) {
        const earlier = index.owner(entry);
        if (earlier === Infinity) continue;
        if (!seen.has(earlier)) seen.set(earlier, { earlier, position, count: 0, example: entry.value });
        seen.get(earlier).count++;
      }
      conflicts.push(...seen.values());
      index.add(item, position);
    });
    return {conflicts, index};
  }

  // Stable topological order. Prefer strict subsets or one-way partial coverage.
  // If both directions have unique collisions the user keeps the tie-break.
  function suggest(rows) {
    const indexes = rows.map(({item}) => {
      const index = coverage();
      index.add(item, 0);
      return index;
    });
    const parents = rows.map(() => new Set());
    for (let i = 0; i < rows.length; i++) {
      for (let j = i + 1; j < rows.length; j++) {
        const a = rows[i].item, b = rows[j].item;
        if ((a.view === 'regions') !== (b.view === 'regions')) continue;
        if (a.view === 'regions' && a.category !== b.category) continue;
        const ae = entries(a), be = entries(b);
        const x = ae.filter(r => indexes[j].owner(r) === 0).length;
        const y = be.filter(r => indexes[i].owner(r) === 0).length;
        if (x === ae.length && y === be.length) continue;
        if (x === ae.length) parents[j].add(i);
        else if (y === be.length) parents[i].add(j);
        else if (x || y) {
          if (a.name === 'Apple-CDN' || (x && !y)) parents[j].add(i);
          else if (b.name === 'Apple-CDN' || (y && !x)) parents[i].add(j);
          else if (a.view === 'specific' && b.view !== 'specific') parents[j].add(i);
          else if (b.view === 'specific' && a.view !== 'specific') parents[i].add(j);
        }
      }
    }
    const left = new Set(rows.map((_,i) => i)), ordered = [];
    while (left.size) {
      const available = [...left].filter(i => ![...parents[i]].some(j => left.has(j)));
      if (!available.length) return null;
      const i = available.find(j => rows[j].item.view !== 'regions') ?? available[0];
      left.delete(i);
      ordered.push(rows[i]);
    }
    return ordered;
  }

  function lineFor(row, origin, commit, extended) {
    const { item } = row;
    let name = row.policy.trim();
    if (!name || /[,;"#=\r\n\u0000-\u001f]/.test(name) || name.includes('//')) return '';
    if (/\s/.test(name)) name = '"' + name + '"';
    const domain = item.hasDomainSet;
    let url = domain ? item.domainSetUrl : item.rawUrl;
    if (origin === 'pages') url = domain ? item.domainSetMirrorUrl : item.mirrorUrl;
    if (origin === 'pin') {
      if (!/^[0-9a-f]{40}$/i.test(commit || '')) return '';
      url = url.replace('/main/', '/' + commit + '/');
    }
    const parts = [domain ? 'DOMAIN-SET' : 'RULE-SET', url, name];
    if (item.view === 'regions' || item.ipOnly) parts.push('no-resolve');
    else if (extended) parts.push('extended-matching');
    return parts.join(',');
  }

  function compare(text, index) {
    let total = 0, covered = 0, skipped = 0;
    const missed = [];
    for (const raw of text.split(/\r?\n/)) {
      const line = raw.trim();
      if (!line || /^(#|;|\/\/)/.test(line)) continue;
      let [kind, value] = line.split(',');
      kind = kind.trim().toUpperCase();
      if (value === undefined) {
        value = line.replace(/^\./, '');
        kind = line.startsWith('.') ? 'DOMAIN-SUFFIX' : 'DOMAIN';
      }
      value = value.trim().toLowerCase().replace(/\.$/, '');
      let net = null;
      if (kind === 'IP-CIDR' || kind === 'IP-CIDR6') {
        net = network(value);
        if (!net || net.bits !== (kind === 'IP-CIDR6' ? 128 : 32)) { skipped++; continue; }
      } else if (!['DOMAIN','DOMAIN-SUFFIX'].includes(kind) ||
                 !/^[a-z0-9.-]+$/.test(value) || !ruleMatcher.isTarget(value) ||
                 ruleMatcher.parseAddress(value)) {
        skipped++; continue;
      }
      total++;
      if (index.owner({ kind, value, net }) !== Infinity) covered++;
      else missed.push(kind + ',' + value);
    }
    return {total, covered, skipped, missed};
  }
  return {inspect, suggest, compare, lineFor};
})();

function createPlanner({ensureExtra, items, summary, escapeHtml: esc, copyText, showToast}) {
  const $ = id => document.getElementById(id);
  const dialog = $('planner');
  const bundle = name => 'Bundles/RuleSet/' + name + '.list';
  const apple = name => 'Surge/Apple/' + name + '.list';
  const specific = name => 'Specific/Apple/' + name + '.list';
  const recipes = [
    [[bundle('Gemini'),'AI'],[bundle('YouTube'),'流媒体'],[bundle('Google'),'Google']],
    [[specific('TestFlight'),'TestFlight'],[apple('Push'),'APNs'],[specific('AppleNews'),'Apple海外'],
     [specific('Podcasts'),'播客'],[specific('Books'),'图书'],[specific('AppVerification'),'DIRECT'],
     [specific('ApplePay'),'DIRECT'],[apple('AppleAccount'),'DIRECT'],[apple('SoftwareUpdate'),'DIRECT'],
     [bundle('Apple-CDN'),'DIRECT'],[apple('AppleMusic'),'AppleMusic'],[apple('AppleTV'),'Apple海外'],[apple('AppStore'),'App Store'],
     [bundle('Apple'),'DIRECT']],
    [['Surge/AI/GitHubCopilot.list','AI'],[bundle('GitHub'),'开发'],[bundle('Microsoft'),'办公'],[bundle('Developer'),'开发']],
    [[bundle('Network-DNS'),'DNS'],[bundle('Google'),'Google'],['Regions/APNIC/CN.list','DIRECT']],
    [[bundle('Network-DNS'),'DNS'],[bundle('APNs-IP'),'APNs'],[bundle('Telegram-IP'),'Telegram'],
     [bundle('ChatGPT-Voice-IP'),'AI'],[bundle('Google-IP'),'Google']]
  ];
  let library = [], rows = [], byId, limit = 15, evaluated, timer, previousOrder;
  const bench = createWorkbench({summary, library:() => byId, notify: notice, escapeHtml:esc,
    selection: () => rows, output: () => $('planOutput').value});
  const selected = id => rows.find(r => r.item.id === id);
  const title = item => `<div class="plan-title"><strong>${esc(item.title)}</strong><code>${esc(item.subtitle)}</code></div>`;
  function notice(message) {
    $('planNotice').textContent = message;
    $('planNotice').hidden = false;
    clearTimeout(timer);
    timer = setTimeout(() => { $('planNotice').hidden = true; }, 2400);
  }
  function add(id, policy = '') {
    if (selected(id) || !byId.has(id)) return;
    previousOrder = null;
    rows.push({ item: byId.get(id), policy });
  }
  function renderLibrary() {
    const term = $('planSearch').value.trim().toLowerCase();
    const matches = library.filter(item => !term || item._hay.includes(term) || item.id.toLowerCase().includes(term));
    $('planTotal').textContent = matches.length + ' 项';
    $('planLibrary').innerHTML = matches.slice(0, limit).map(item => {
      const has = selected(item.id);
      return `<div class="plan-entry">${title(item)}<button class="btn btn-sm" data-add="${esc(item.id)}" ${has ? 'disabled' : ''}>${has ? '已选' : '添加'}</button></div>`;
    }).join('') || '<p>没有匹配项，请试试英文文件名。</p>';
    $('morePlan').hidden = matches.length <= limit;
  }

  function exportRules() {
    const lines = rows.map(r => planRules.lineFor(r, $('planOrigin').value, summary.commit, $('planExtended').checked));
    const ready = rows.length && lines.every(Boolean);
    $('planOutput').value = ready ? lines.join('\n') : '';
    $('copyPlan').disabled = $('savePlan').disabled = !ready;
    $('planStatus').textContent = ready ? `${rows.length} 行 · 仅含规则，不包含节标题` :
      (rows.length ? '请补全策略名，避免逗号、引号与注释字符。' : '请先添加规则或使用组合示例。');
  }

  function showNotes() {
    const notes = evaluated.conflicts.map(c => {
      const a = rows[c.earlier], b = rows[c.position];
      const same = a.policy.trim() && a.policy.trim() === b.policy.trim();
      return `<div class="plan-note ${same ? 'quiet' : ''}"><strong>${esc(a.item.name)}</strong> 在前，已覆盖 ${esc(b.item.name)} 的 ${c.count}/${b.item.count} 条${same ? '（同策略）' : ''}。<br><code>${esc(c.example)}</code></div>`;
    });
    if (selected(apple('AppStore')) && !selected(bundle('Apple-CDN'))) notes.push('<div class="plan-note quiet">AppStore 包括 TestFlight、设备证明和共享商店资源。需要不同策略时，先放对应的细分规则。</div>');
    for (const {item} of rows) {
      if (item.variantOf && selected(bundle(item.variantOf))) {
        notes.push(`<div class="plan-note">${esc(item.name)} 与完整版共用主库。一般只需保留其中一个。</div>`);
      }
    }
    const shared = new Set(rows.flatMap(r => r.item.shared || []));
    if (shared.size) notes.push(`<details class="plan-note quiet"><summary>共享平台与用户内容 · ${shared.size} 个范围</summary>${
      [...shared].map(h=>`<p><b>${esc(h)}</b>　${esc(summary.sharedReview[h])}</p>`).join('')
    }</details>`);
    if (selected(bundle('Google-IP'))) notes.push('<div class="plan-note quiet">Google-IP 也匹配公共 DNS 地址，建议将独立 DNS 规则放在前面。Google-IP 不会主动解析域名。</div>');
    if (selected(bundle('ChatGPT-Voice-IP'))) notes.push('<div class="plan-note quiet">ChatGPT 语音主要使用 UDP 3478。此包匹配地址，不单独限制端口。</div>');
    if (rows.some(r => r.item.view === 'regions')) notes.push('<div class="plan-note quiet">地区 IP 默认不触发 DNS，请放在服务规则之后。</div>');
    $('orderingNotes').innerHTML = notes.join('');
  }
  function probe() {
    const value = $('planHost').value.trim(), host = ruleMatcher.normalize(value);
    if (!value || !ruleMatcher.isTarget(value)) {
      $('planResult').textContent = value ? '请输入完整域名、URL 或 IP 地址。' : '选择样例或输入请求目标，查看命中顺序。';
      return;
    }
    if (value !== host) $('planHost').value = host;
    const matcher = ruleMatcher(host);
    const results = [];
    rows.forEach(({item,policy},i) => {
      const line = (item.fullRules || item.rules).find(matcher);
      if (line) results.push(`<div class="plan-match"><strong>${results.length ? '也匹配' : '首次匹配'} · ${i+1}　${esc(item.name)} → ${esc(policy.trim() || '未填写策略')}</strong><code>${esc(line)}</code></div>`);
    });
    $('planResult').innerHTML = results.join('') || '已选规则未命中，将继续检查后续规则。';
  }
  function render() {
    evaluated = planRules.inspect(rows);
    $('legacyReport').textContent = '';
    $('selectionSize').textContent = rows.length ? ' · ' + rows.length : '';
    $('planCount').textContent = rows.length || '';
    $('emptyPlan').disabled = !rows.length;
    $('suggestOrder').disabled = rows.length < 2;
    $('undoOrder').hidden = !previousOrder;
    $('selectedRules').innerHTML = rows.map(({item,policy}, i) =>
      `<div class="plan-entry edit"><span class="plan-index">${i+1}</span>${title(item)}
       <input aria-label="第 ${i+1} 项策略" data-policy="${i}" placeholder="策略名称" maxlength="100" autocomplete="off" value="${esc(policy)}">
       <div class="plan-controls">
       <button class="btn btn-sm" data-move="-1" data-at="${i}" aria-label="第 ${i+1} 项上移" ${i ? '' : 'disabled'}>↑</button>
       <button class="btn btn-sm" data-move="1" data-at="${i}" aria-label="第 ${i+1} 项下移" ${i+1===rows.length ? 'disabled' : ''}>↓</button>
       <button class="btn btn-sm" data-move="0" data-at="${i}" aria-label="移除第 ${i+1} 项">×</button></div></div>`
    ).join('') || '<p class="plan-empty">从下方添加规则，或选择上方示例。</p>';
    const shared = summary.overlaps.filter(p => selected(bundle(p.a)) && selected(bundle(p.b)));
    const examples = [...new Set([...rows.slice(0, 2).map(r => r.item.matchSample),
      ...shared.map(p => p.examples[0].split('/')[0]), ...rows.map(r => r.item.matchSample)].filter(Boolean))];
    $('planExamples').innerHTML = examples.slice(0,6).map(host => `<button data-target="${esc(host)}">${esc(host)}</button>`).join('');
    showNotes();
    renderLibrary();
    exportRules();
    probe();
  }
  $('selectedRules').addEventListener('input', e => {
    if (!e.target.matches('[data-policy]')) return;
    rows[Number(e.target.dataset.policy)].policy = e.target.value;
    exportRules(); showNotes(); probe();
  });
  dialog.addEventListener('click', e => {
    const btn = e.target.closest('button');
    if (!btn) return;
    const d = btn.dataset;
    if (d.recipe !== undefined) {
      const recipe = recipes[Number(d.recipe)];
      recipe.forEach(args => add(...args));
      const initial = byId.get(recipe[0][0]);
      $('planHost').value = initial?.matchSample || '';
      render();
    } else if (d.add) {
      add(d.add);
      render();
      $('selectedRules').querySelector('[data-policy="' + (rows.length - 1) + '"]')?.focus();
    } else if (d.move !== undefined) {
      const i = Number(d.at), move = Number(d.move);
      previousOrder = null;
      const [row] = rows.splice(i, 1);
      if (move) rows.splice(i+move, 0, row);
      render();
      $('selectedRules').querySelector('[data-at="' + (i+move) + '"]:not(:disabled)')?.focus({preventScroll:true});
    } else if (d.target) {
      $('planHost').value = d.target;
      probe();
    }
  });
  $('planSearch').oninput = () => { limit = 15; renderLibrary(); $('planLibrary').scrollTop = 0; };
  $('morePlan').onclick = () => { limit += 25; renderLibrary(); };
  $('emptyPlan').onclick = () => { previousOrder = null; rows = []; $('planHost').value = ''; render(); };
  $('undoOrder').onclick = () => {
    if (previousOrder) { rows = previousOrder; previousOrder = null; render(); }
  };
  $('suggestOrder').onclick = () => {
    const ordered = planRules.suggest(rows);
    if (!ordered) { notice('存在相互覆盖，请手动调整。'); return; }
    const changed = ordered.some((row,i) => row !== rows[i]);
    if (changed) previousOrder = rows;
    rows = ordered; render(); notice(changed ? '已优先排列细分规则，请复核重叠项。' : '暂无可自动调整的顺序。');
  };
  $('legacyClear').onclick = () => { $('legacyInput').value = ''; $('legacyReport').textContent = ''; };
  $('legacyInput').oninput = () => { $('legacyReport').textContent = ''; };
  $('legacyRun').onclick = () => {
    const {total,covered,skipped,missed} = planRules.compare($('legacyInput').value, evaluated.index);
    $('legacyReport').textContent = `完整覆盖 ${covered}/${total} 条，跳过 ${skipped} 行。仅比较匹配范围，不比较策略。\n` +
      (missed.length ? '未完整覆盖' + (missed.length > 100 ? '（前 100 条）' : '') + '\n' + missed.slice(0,100).join('\n') : '');
  };
  $('planOrigin').onchange = $('planExtended').onchange = exportRules;
  $('probePlan').onclick = probe;
  $('planHost').onkeydown = e => { if (e.key === 'Enter') probe(); };
  $('planHost').oninput = () => { $('planResult').textContent = '按回车或点击检查。'; };
  $('planHost').onchange = probe;
  $('copyPlan').onclick = async () => {
    const ok = await copyText($('planOutput').value);
    if (!ok) $('planOutput').select();
    notice(ok ? '已复制规则片段。' : '已选中片段，请手动复制。');
  };
  $('savePlan').onclick = () => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([$('planOutput').value+'\n'], {type:'text/plain;charset=utf-8'}));
    a.download = 'FlowAtlas-Surge.txt'; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  };
  $('closePlan').onclick = () => dialog.close();
  dialog.addEventListener('close', () => {
    $('legacyClear').click();
    $('planHost').value = '';
    $('planResult').textContent = '';
    bench.clear();
    if (['#planner','#trace','#versions','#migrate'].includes(location.hash)) history.replaceState(null, '', location.pathname + location.search);
  });
  dialog.querySelector('option[value=pin]').disabled = !summary.commit;
  return { async open(id, mode) {
    if (dialog.open) return;
    try { await ensureExtra(); } catch { showToast('目录未加载完整，请刷新页面后重试。'); return; }
    if (!byId) {
      library = items();
      byId = new Map(library.map(x => [x.id,x]));
    }
    bench.start(id ? 'build' : mode || location.hash.slice(1));
    if (id) { add(id); $('planHost').value = byId.get(id)?.matchSample || ''; }
    render();
    if (!dialog.open) dialog.showModal();
    dialog.scrollTop = 0;
  }};
}
