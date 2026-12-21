/* No user inputs are stored, attached to URLs, or sent to the network. */
function createWorkbench({summary, library, selection, output, notify, escapeHtml:esc}) {
  const $ = id => document.getElementById(id);
  const modes = ['build','migrate','trace','versions'];
  const labels = {changed:'策略改变', added:'新增命中', lost:'不再命中', unknown:'无法确定', same:'策略相同', miss:'均未命中'};
  let versions = [], loaded = false, last = null, current = 'build', fileSeq = 0;
  const chosen = () => versions.find(v => v.commit === $('historyBase').value);
  const parse = (raw, old, extra={}) => atlasReplay.parse(raw,library(),old,
    {history:versions,commit:summary.commit,...extra});
  function download(name, content) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([content],{type:'text/plain;charset=utf-8'}));
    a.download = name; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1200);
  }
  function stats(values) {
    return values.map(([title,n]) => `<div><span>${esc(title)}</span><strong>${n.toLocaleString()}</strong></div>`).join('');
  }
  function showHistory() {
    const v = chosen();
    const entries = Object.entries(v?.changes || {});
    $('historyDownload').disabled = !v;
    $('historyStats').innerHTML = stats([['新增文件','added'],['内容变化','changed'],['移除文件','removed']]
      .map(([name,type]) => [name,entries.filter(([,c])=>c.status===type).length]));
    const q = $('historyFilter').value.trim().toLowerCase();
    $('historyList').innerHTML = entries.filter(([name])=>name.toLowerCase().includes(q)).map(([name,c])=>{
      const lines = [...c.plus.map(x=>'+ '+x),...c.minus.map(x=>'- '+x)];
      return `<details><summary>${esc(name)} <small>+${c.plus.length} / −${c.minus.length}</small></summary>
        <pre>${esc(lines.slice(0,100).join('\n'))}</pre>${lines.length>100?'显示前 100 行，完整变更见下载文件。':''}</details>`;
    }).join('') || '<p>没有可显示的变更，请选择旧版目录或更换关键词。</p>';
  }
  async function loadHistory() {
    if (loaded) return;
    loaded = true;
    try {
      const suffix = summary.commit ? '?v=' + encodeURIComponent(summary.commit) : '';
      const response = await fetch('./data/history.json' + suffix);
      if (!response.ok) throw new Error();
      const data = await response.json();
      if (data.commit !== summary.commit) throw new Error();
      versions = data.versions;
      for (const v of versions) $('historyBase').append(new Option(v.version+' · '+v.commit.slice(0,8),v.commit));
      if (current === 'versions' && versions.length) $('historyBase').value = versions[0].commit;
      $('historyStatus').textContent = '当前 '+summary.version+' · '+(summary.revision||'源码包');
      if (!versions.length) $('historyStatus').textContent += ' · 无历史快照';
    } catch {
      loaded = false;
      $('historyStatus').textContent = '历史目录不可用，仅能试算当前版本。';
    }
    showHistory();
  }
  function invalidate() {
    last = null;
    $('traceActions').hidden = true;
    for (const id of ['traceTable','traceStats','traceStatus']) $(id).textContent = '';
  }
  function resetMigration() {
    $('migratedText').value = '';
    $('migrationDetails').textContent = '';
    $('saveMigration').disabled = $('simulateMigration').disabled = true;
  }
  function clear() {
    fileSeq++;
    for (const id of ['sourceText','requestText','customRules','requestFile','historyFilter']) $(id).value = '';
    $('upgradePinned').checked = false;
    $('traceMode').value = 'selected';
    $('historyBase').value = '';
    invalidate(); resetMigration();
  }
  function switchTo(mode) {
    current = modes.includes(mode) ? mode : 'build';
    $('buildPanel').hidden = current !== 'build';
    $('bench').hidden = current === 'build';
    $('historyPanel').hidden = current !== 'versions';
    $('tracePanel').hidden = current !== 'trace';
    $('migratePanel').hidden = current !== 'migrate';
    $('sourcePanel').hidden = current === 'versions' || (current === 'trace' && $('traceMode').value === 'observed');
    $('customRules').hidden = $('traceMode').value !== 'manual';
    for (const b of document.querySelectorAll('[data-work]')) b.setAttribute('aria-pressed',String(b.dataset.work === current));
    if (current !== 'build') loadHistory();
    if (current === 'versions' && !chosen() && versions.length) {
      $('historyBase').value = versions[0].commit;
      resetMigration();
    }
    if (current === 'versions') showHistory();
    invalidate();
    $('planner').scrollTop = 0;
  }
  $('planner').querySelector('.bench-tabs').onclick = e => {
    const b = e.target.closest('[data-work]');
    if (b) switchTo(b.dataset.work);
  };
  $('historyFilter').oninput = showHistory;
  $('historyDownload').onclick = () => {
    if (chosen()) download('FlowAtlas-diff.json',JSON.stringify({...chosen(),current:summary.commit},null,2));
  };
  $('historyBase').onchange = () => { invalidate();resetMigration();showHistory(); };
  $('forgetInputs').onclick = () => { clear(); switchTo(current); notify('已清除导入内容'); };
  $('sourceText').oninput = () => { invalidate();resetMigration(); };
  $('useSelected').onclick = () => {
    if (!output()) return notify('请先选包并填写策略名称。');
    $('sourceText').value=output();invalidate();resetMigration();
  };
  $('migrationOrigin').querySelector('[value=pin]').disabled = !summary.commit;
  $('migrationOrigin').onchange = $('upgradePinned').onchange = resetMigration;
  $('previewMigration').onclick = () => {
    resetMigration();
    if (!$('sourceText').value.trim()) return notify('请粘贴 [Rule] 规则片段。');
    try {
      const data = parse($('sourceText').value,chosen(),{origin:$('migrationOrigin').value,upgradePinned:$('upgradePinned').checked});
      $('migrationDetails').textContent = `转换 ${data.changed} 行，${data.unknown.length} 行无法模拟，已保留。` +
        data.unknown.slice(0,8).map(x=>' 第 '+x.line+' 行 · '+x.reason).join('。');
      $('migratedText').value = data.text;
      $('saveMigration').disabled = $('simulateMigration').disabled = !data.text.trim();
    } catch { notify('无法识别规则节或提交版本，请检查输入。'); }
  };
  $('saveMigration').onclick = () => download('FlowAtlas-migrated.txt',$('migratedText').value+'\n');
  $('simulateMigration').onclick = () => {
    $('customRules').value = $('migratedText').value;
    $('traceMode').value = 'manual'; switchTo('trace');
  };
  $('traceMode').onchange = () => switchTo('trace');
  $('requestText').oninput = () => { fileSeq++; invalidate(); };
  $('customRules').oninput = invalidate;
  $('requestFile').onchange = async e => {
    const file = e.target.files[0], seq = ++fileSeq;
    invalidate();
    if (!file) return;
    $('requestText').value = '';
    if (file.size > 5e6) return notify('文件超过 5 MB，请使用命令行回放。');
    try {
      const value = await file.text();
      if (seq === fileSeq) $('requestText').value = value;
    } catch { notify('读取失败，请选择文本文件。'); }
  };
  $('traceDemo').onclick = () => {
    if (['sourceText','customRules','requestText'].some(id => $(id).value.trim()) &&
        !window.confirm('载入示例将替换本页现有规则和样本，是否继续？')) return;
    const sample = (name,policy) => {
      const item = library().get('Bundles/RuleSet/'+name+'.list');
      return planRules.lineFor({item,policy},'pages',summary.commit,false);
    };
    const google = sample('Google','Google'), gemini = sample('Gemini','AI'), yt = sample('YouTube','流媒体');
    clear();
    $('sourceText').value = [google,gemini,yt].join('\n');
    $('customRules').value = [gemini,yt,google].join('\n');
    $('requestText').value = ['gemini.google.com','youtubei.googleapis.com','www.google.com','example.invalid'].join('\n');
    $('traceMode').value = 'manual';switchTo('trace');
    $('playTrace').click();
  };
  function explain(match, observed) {
    if (!match) return esc(observed || '无日志策略');
    const hit = match.winner;
    if (!hit) return match.uncertain ? '无法确定' : '未命中';
    return `<b>${match.uncertain?'候选 · ':''}${esc(hit.policy)}</b><small>第 ${hit.line} 行 · ${esc(hit.source)}</small>
      <code>${esc(hit.match)}</code>${match.next ? '<small>后续 · '+esc(match.next.policy)+' · '+esc(match.next.match)+'</small>' : ''}`;
  }
  function table() {
    if (!last) return;
    const f = $('traceFilter').value;
    const list = last.rows.filter(x => f==='all' || x.status===f || (f==='important' && !['same','miss'].includes(x.status)));
    $('traceTable').innerHTML = list.slice(0,120).map(x => `<article><div><b>${esc(x.host)}</b>
      <span class="bench-label">${labels[x.status]} · ${x.count} 次</span></div>
      <div class="bench-sides"><div>原　${explain(x.before,x.observed)}</div><div>新　${explain(x.after)}</div></div></article>`).join('') +
      (list.length > 120 ? '<p>已展示前 120 项，完整明细见本地报告。</p>':'') || '<p>当前筛选下没有结果。</p>';
  }
  $('traceFilter').onchange = table;
  $('downloadTrace').onclick = () => {
    if (last) download('FlowAtlas-replay.json',JSON.stringify(last,null,2));
  };
  $('playTrace').onclick = () => {
    invalidate();
    const mode = $('traceMode').value, raw = $('requestText').value, original = $('sourceText').value;
    if (new Blob([raw]).size > 5e6) return notify('样本超过 5 MB，请使用命令行。');
    if (mode==='version' && !chosen()) return notify('请选择要对比的旧目录。');
    if (mode!=='observed' && !original.trim()) return notify('请补充原有规则。');
    if (['selected','observed'].includes(mode) && !output()) return notify('请先选包并填写策略名称。');
    try {
      const log = atlasReplay.traces(raw);
      if (!log.length || log.length>20000) return notify('请提供 1 至 20,000 条有效请求。');
      const before = mode === 'observed' ? null : parse(original,chosen());
      const after = mode === 'version' ? parse(original,null) : mode === 'manual'
        ? parse($('customRules').value,null) : atlasReplay.selected(selection());
      if (!after.rules.length && !after.unknown.length) return notify('请填写新规则。');
      last = atlasReplay.replay(log,before,after);
      last.unmodeled = {before:before?.unknown || [], after:after.unknown};
      last.extended = {before:before?.notes || [], after:after.notes};
      last.versions = {base:chosen()?.commit || summary.commit, current:summary.commit};
      $('traceStatus').textContent = `有效请求 ${last.total} 次，共 ${last.distinct} 个目标。无法模拟的规则行数　原 ${last.unmodeled.before.length} · 新 ${last.unmodeled.after.length}。`;
      $('traceStats').innerHTML = stats(Object.entries(labels).map(([key,name])=>[name,last.counts[key]]));
      $('traceFilter').value = 'all';$('traceActions').hidden = false;table();
      $('traceStatus').scrollIntoView({block:'center'});
    } catch { notify('请检查 [Rule]、请求 JSON 或 CSV 格式。'); }
  };
  return {start:switchTo, clear};
}
