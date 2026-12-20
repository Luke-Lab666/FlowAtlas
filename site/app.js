(() => {
  const VIEW_NOTES = {
    bundles: '聚合包从主库已补证规则自动编译、去重并稳定排序。纯域名聚合包推荐在 Surge 中使用 DOMAIN-SET；含官方服务 IP 的包请使用 RULE-SET。',
    surge: '主库按 23 个业务场景划分原子规则，包含精确主机、域名后缀与带 no-resolve 的第一方官方服务 IP。',
    exact: '精确版仅保留明确核对的单个主机（全部为 DOMAIN），不匹配未列出的子域或动态节点。',
    specific: '细分版提取自已补证主库的单一业务主机（如登录、下载、API），在 Surge 中须排在对应主库或聚合包之前。',
    regions: 'APNIC 地区分配网段，同时提供 IPv4、IPv6 与合并版（v4+v6）。仅代表登记分配地区，按需在 RULE-SET 行尾控制 no-resolve。',
  };

  const state = {
    primary: null,
    extra: null,
    extraPromise: null,
    view: 'bundles',
    category: 'all',
    filter: 'all',
    query: '',
    activeItem: null,
    inFileQuery: '',
  };

  const $ = (id) => document.getElementById(id);

  function escapeHtml(text) {
    return String(text)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  let toastTimer = null;
  function showToast(msg) {
    const el = $('toast');
    el.textContent = msg;
    el.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { el.hidden = true; }, 1800);
  }

  async function copyText(text, label) {
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(text);
      } else {
        const area = document.createElement('textarea');
        area.value = text;
        area.setAttribute('readonly', '');
        area.style.position = 'fixed';
        area.style.opacity = '0';
        document.body.appendChild(area);
        area.select();
        document.execCommand('copy');
        document.body.removeChild(area);
      }
      showToast(label || '已复制到剪贴板');
      return true;
    } catch (_) {
      showToast('复制失败，请手动选中复制');
      return false;
    }
  }

  function syncThemeLabel() {
    const isDark = document.documentElement.dataset.theme === 'dark';
    $('themeLabel').textContent = isDark ? '浅色' : '深色';
    $('themeToggle').setAttribute('aria-pressed', String(isDark));
  }

  function initTheme() {
    syncThemeLabel();
    $('themeToggle').addEventListener('click', () => {
      const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
      document.documentElement.dataset.theme = next;
      try { localStorage.setItem('flowatlas-theme', next); } catch (_) {}
      syncThemeLabel();
    });
  }

  async function ensureExtra() {
    if (state.extra) return state.extra;
    if (!state.extraPromise) {
      state.extraPromise = fetch('./data/extra.json')
        .then((res) => {
          if (!res.ok) throw new Error('HTTP ' + res.status);
          return res.json();
        })
        .then((data) => {
          state.extra = data;
          return data;
        });
    }
    return state.extraPromise;
  }

  function itemsForView(view) {
    if (!state.primary) return [];
    if (view === 'bundles') return state.primary.bundles;
    if (view === 'surge') return state.primary.surge;
    if (view === 'regions') return state.primary.regions;
    if (view === 'exact') return state.extra ? state.extra.exact : [];
    if (view === 'specific') return state.extra ? state.extra.specific : [];
    return [];
  }

  function renderMetrics(summary) {
    $('mBundles').textContent = summary.bundleRuleSetCount.toLocaleString();
    $('mSurge').textContent = summary.surgeFileCount.toLocaleString();
    $('mRules').textContent = summary.surgeRuleCount.toLocaleString();
    $('mRegions').textContent = summary.regionFileCount.toLocaleString();
    $('versionTag').textContent = `APNIC ${summary.apnicSerial}`;

    const tabCounts = {
      bundles: summary.bundleRuleSetCount,
      surge: summary.surgeFileCount,
      exact: summary.exactFileCount,
      specific: summary.specificFileCount,
      regions: summary.regionFileCount,
    };
    document.querySelectorAll('[data-count]').forEach((el) => {
      const key = el.getAttribute('data-count');
      if (tabCounts[key] !== undefined) el.textContent = tabCounts[key];
    });
  }

  function filterItems(rawItems) {
    const q = state.query.trim().toLowerCase();
    const matched = [];
    for (const item of rawItems) {
      if (state.filter === 'ip' && !item.hasIp) continue;
      if (state.filter === 'stale' && (!item.staleHosts || item.staleHosts.length === 0)) continue;

      let matchedRule = null;
      if (q) {
        const hay = `${item.title} ${item.name} ${item.subtitle} ${item.categoryLabel} ${item.scenario}`.toLowerCase();
        if (!hay.includes(q)) {
          matchedRule = item.rules.find((r) => r.toLowerCase().includes(q)) || null;
          if (!matchedRule) continue;
        } else {
          matchedRule = item.rules.find((r) => r.toLowerCase().includes(q)) || null;
        }
      }
      matched.push({ item, matchedRule });
    }
    return matched;
  }

  function renderCategories(allMatching) {
    const counts = new Map();
    const labels = new Map();
    for (const { item } of allMatching) {
      counts.set(item.category, (counts.get(item.category) || 0) + 1);
      labels.set(item.category, item.categoryLabel);
    }

    if (state.category !== 'all' && !counts.has(state.category)) {
      state.category = 'all';
    }

    const list = $('categoryList');
    const entries = [['all', '全部分类', allMatching.length]];
    for (const [key, count] of counts.entries()) {
      entries.push([key, labels.get(key), count]);
    }

    list.innerHTML = entries.map(([key, label, count]) => `
      <li>
        <button type="button" class="cat-btn${state.category === key ? ' is-active' : ''}" data-cat="${escapeHtml(key)}">
          <span>${escapeHtml(label)}</span>
          <span class="cat-count">${count}</span>
        </button>
      </li>
    `).join('');
  }

  function primarySurgeLine(item) {
    const policy = item.example.includes(',DIRECT') ? 'DIRECT' : 'PROXY';
    if (item.domainSetUrl) {
      return `DOMAIN-SET,${item.domainSetUrl},${policy}`;
    }
    if (item.view === 'regions' && !item.name.startsWith('CN')) {
      return `RULE-SET,${item.rawUrl},${policy},no-resolve`;
    }
    return `RULE-SET,${item.rawUrl},${policy}`;
  }

  function renderTable() {
    $('viewNote').textContent = VIEW_NOTES[state.view] || '';
    const rawItems = itemsForView(state.view);
    const allMatching = filterItems(rawItems);
    renderCategories(allMatching);

    const visible = state.category === 'all'
      ? allMatching
      : allMatching.filter(({ item }) => item.category === state.category);

    const totalRules = visible.reduce((sum, { item }) => sum + item.count, 0);
    $('resultsSummary').textContent = `显示 ${visible.length} 份规则集 · 合计 ${totalRules.toLocaleString()} 条规则`;

    const tbody = $('ruleTbody');
    const empty = $('emptyState');
    const wrap = tbody.closest('.rule-table-wrap');

    if (visible.length === 0) {
      tbody.innerHTML = '';
      wrap.hidden = true;
      empty.hidden = false;
      return;
    }

    wrap.hidden = false;
    empty.hidden = true;

    tbody.innerHTML = visible.map(({ item, matchedRule }) => {
      const badges = [];
      if (item.hasIp) badges.push('<span class="badge badge-accent">含 IP</span>');
      if (item.staleHosts && item.staleHosts.length) {
        badges.push(`<span class="badge badge-warn">暂未解析 ${item.staleHosts.length}</span>`);
      }
      const matchHtml = matchedRule
        ? `<div class="row-match">命中：${escapeHtml(matchedRule)}</div>`
        : '';
      return `
        <tr data-id="${escapeHtml(item.id)}" tabindex="0">
          <td class="col-title">
            <div class="row-head">
              <span class="row-title">${escapeHtml(item.title)}</span>
              <span class="badge">${escapeHtml(item.categoryLabel)}</span>
              ${badges.join('')}
            </div>
            <div class="row-path">${escapeHtml(item.subtitle)}</div>
            <p class="row-scenario">${escapeHtml(item.scenario)}</p>
            ${matchHtml}
          </td>
          <td class="col-format">
            <span class="badge">${escapeHtml(item.format)}</span>
          </td>
          <td class="col-count">
            <span class="count-num">${item.count.toLocaleString()}</span>
          </td>
          <td class="col-actions">
            <div class="row-actions">
              <button type="button" class="btn btn-sm" data-copy-ref="${escapeHtml(item.id)}">复制引用</button>
              <a class="btn btn-sm" href="${escapeHtml(item.rawUrl)}" target="_blank" rel="noopener" data-stop="1">原文</a>
            </div>
          </td>
        </tr>
      `;
    }).join('');
  }

  function findItemById(id) {
    for (const view of ['bundles', 'surge', 'regions', 'exact', 'specific']) {
      const found = itemsForView(view).find((x) => x.id === id);
      if (found) return found;
    }
    return null;
  }

  function renderDetailLines(item) {
    const q = (state.inFileQuery || state.query).trim().toLowerCase();
    const inQ = state.inFileQuery.trim().toLowerCase();
    const staleSet = new Set(item.staleHosts || []);
    const list = $('detailLines');

    const rows = [];
    item.rules.forEach((line, idx) => {
      if (inQ && !line.toLowerCase().includes(inQ)) return;
      const isHit = Boolean(q) && line.toLowerCase().includes(q);
      const parts = line.split(',');
      const val = parts[1] || '';
      const isStale = staleSet.has(val);
      rows.push(`
        <li class="line-item${isHit ? ' is-hit' : ''}">
          <div class="line-left">
            <span class="line-no">${idx + 1}</span>
            <code class="line-code">${escapeHtml(line)}</code>
            ${isStale ? '<span class="badge badge-warn">DNS 暂未解析</span>' : ''}
          </div>
          <button type="button" class="line-copy" data-copy-line="${escapeHtml(line)}">复制</button>
        </li>
      `);
    });

    list.innerHTML = rows.length
      ? rows.join('')
      : '<li class="line-item"><span class="detail-text">当前文件内无匹配条目</span></li>';
  }

  function openDetail(item) {
    state.activeItem = item;
    state.inFileQuery = '';
    $('inFileFilter').value = '';
    $('inFileFilter').hidden = item.rules.length <= 12;

    const meta = [
      `<span class="badge">${escapeHtml(item.categoryLabel)}</span>`,
      `<span class="badge badge-accent">${escapeHtml(item.format)}</span>`,
      `<span class="badge">${item.count.toLocaleString()} 条</span>`,
    ];
    if (item.hasIp) meta.push('<span class="badge">含 IP 规则</span>');
    $('detailMeta').innerHTML = meta.join('');
    $('detailTitle').textContent = item.title;
    $('detailPath').textContent = item.subtitle;

    const actionButtons = [
      `<button type="button" class="btn btn-primary" id="copyPrimaryRefBtn">复制 Surge 引用</button>`,
      `<a class="btn" href="${escapeHtml(item.rawUrl)}" target="_blank" rel="noopener">查看 Raw 原文</a>`,
      `<a class="btn" href="${escapeHtml(item.githubUrl)}" target="_blank" rel="noopener">GitHub 文件</a>`,
    ];
    if (item.domainSetUrl) {
      actionButtons.splice(
        1,
        0,
        `<a class="btn" href="${escapeHtml(item.domainSetUrl)}" target="_blank" rel="noopener">DOMAIN-SET 原文</a>`
      );
    }
    $('detailActions').innerHTML = actionButtons.join('');

    $('copyPrimaryRefBtn').addEventListener('click', () => {
      copyText(primarySurgeLine(item), '已复制 Surge 引用行');
    });

    $('detailScenario').textContent = item.scenario;
    if (item.matchSample) {
      $('detailSample').hidden = false;
      $('detailSample').innerHTML = `典型命中示例：<code>${escapeHtml(item.matchSample)}</code>`;
    } else {
      $('detailSample').hidden = true;
    }

    const staleBox = $('detailStale');
    if (item.staleHosts && item.staleHosts.length) {
      const notes = state.primary.summary.staleHosts || {};
      staleBox.hidden = false;
      staleBox.innerHTML = item.staleHosts
        .map((h) => `<div><strong>状态标注（${escapeHtml(h)}）</strong>：${escapeHtml(notes[h] || '官方资料列出，复核时暂未解析，予以保留。')}</div>`)
        .join('');
    } else {
      staleBox.hidden = true;
      staleBox.innerHTML = '';
    }

    $('detailExample').textContent = item.example;
    $('detailRulesHeading').textContent = `规则正文（${item.count.toLocaleString()} 条）`;

    const truncNote = $('detailTruncateNote');
    if (item.truncated) {
      truncNote.hidden = false;
      truncNote.innerHTML = `该地区文件共 ${item.count.toLocaleString()} 条网段，此处展示前 ${item.rules.length} 条预览，完整列表请打开 <a href="${escapeHtml(item.rawUrl)}" target="_blank" rel="noopener">Raw 原文</a>。`;
      $('copyAllRulesBtn').textContent = '复制预览条目';
    } else {
      truncNote.hidden = true;
      $('copyAllRulesBtn').textContent = '复制全部规则';
    }

    renderDetailLines(item);

    $('drawerBackdrop').hidden = false;
    $('detailDrawer').classList.add('is-open');
    $('detailDrawer').setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  function closeDetail() {
    state.activeItem = null;
    $('drawerBackdrop').hidden = true;
    $('detailDrawer').classList.remove('is-open');
    $('detailDrawer').setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  async function switchView(view) {
    state.view = view;
    state.category = 'all';
    document.querySelectorAll('#viewTabs .tab').forEach((btn) => {
      const active = btn.dataset.view === view;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-selected', String(active));
    });
    if ((view === 'exact' || view === 'specific') && !state.extra) {
      $('resultsSummary').textContent = '正在加载扩展规则索引…';
      try {
        await ensureExtra();
      } catch (_) {
        $('resultsSummary').textContent = '加载失败，请刷新重试。';
        return;
      }
    }
    renderTable();
  }

  function bindEvents() {
    $('viewTabs').addEventListener('click', (e) => {
      const btn = e.target.closest('.tab');
      if (btn) switchView(btn.dataset.view);
    });

    $('categoryList').addEventListener('click', (e) => {
      const btn = e.target.closest('.cat-btn');
      if (!btn) return;
      state.category = btn.dataset.cat;
      renderTable();
    });

    document.querySelector('.filter-group').addEventListener('click', (e) => {
      const btn = e.target.closest('.filter-btn');
      if (!btn) return;
      state.filter = btn.dataset.filter;
      document.querySelectorAll('.filter-btn').forEach((b) => {
        b.classList.toggle('is-active', b === btn);
      });
      renderTable();
    });

    const searchInput = $('searchInput');
    searchInput.addEventListener('input', () => {
      state.query = searchInput.value;
      $('clearSearch').hidden = !state.query;
      renderTable();
    });

    $('clearSearch').addEventListener('click', () => {
      searchInput.value = '';
      state.query = '';
      $('clearSearch').hidden = true;
      renderTable();
      searchInput.focus();
    });

    $('resetFilters').addEventListener('click', () => {
      searchInput.value = '';
      state.query = '';
      state.category = 'all';
      state.filter = 'all';
      $('clearSearch').hidden = true;
      document.querySelectorAll('.filter-btn').forEach((b) => {
        b.classList.toggle('is-active', b.dataset.filter === 'all');
      });
      renderTable();
    });

    $('ruleTbody').addEventListener('click', (e) => {
      if (e.target.closest('[data-stop]')) return;
      const copyBtn = e.target.closest('[data-copy-ref]');
      if (copyBtn) {
        e.stopPropagation();
        const item = findItemById(copyBtn.dataset.copyRef);
        if (item) copyText(primarySurgeLine(item), `已复制 ${item.name} 引用行`);
        return;
      }
      const row = e.target.closest('tr[data-id]');
      if (!row) return;
      const item = findItemById(row.dataset.id);
      if (item) openDetail(item);
    });

    $('ruleTbody').addEventListener('keydown', (e) => {
      if (e.key !== 'Enter') return;
      const row = e.target.closest('tr[data-id]');
      if (!row) return;
      const item = findItemById(row.dataset.id);
      if (item) openDetail(item);
    });

    $('closeDrawer').addEventListener('click', closeDetail);
    $('drawerBackdrop').addEventListener('click', closeDetail);

    $('copyExampleBtn').addEventListener('click', () => {
      if (state.activeItem) copyText(state.activeItem.example, '已复制 Surge 配置示例');
    });

    $('copyAllRulesBtn').addEventListener('click', () => {
      if (state.activeItem) {
        copyText(state.activeItem.rules.join('\n') + '\n', `已复制 ${state.activeItem.rules.length} 条规则`);
      }
    });

    $('inFileFilter').addEventListener('input', (e) => {
      state.inFileQuery = e.target.value;
      if (state.activeItem) renderDetailLines(state.activeItem);
    });

    $('detailLines').addEventListener('click', (e) => {
      const btn = e.target.closest('[data-copy-line]');
      if (!btn) return;
      const line = btn.dataset.copyLine;
      copyText(line, `已复制 ${line}`).then((ok) => {
        if (!ok) return;
        const orig = btn.textContent;
        btn.textContent = '已复制';
        setTimeout(() => { btn.textContent = orig; }, 1200);
      });
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && state.activeItem) {
        closeDetail();
      } else if (e.key === '/' && document.activeElement !== searchInput && !state.activeItem) {
        e.preventDefault();
        searchInput.focus();
      }
    });
  }

  async function boot() {
    initTheme();
    bindEvents();
    try {
      const res = await fetch('./data/index.json');
      if (!res.ok) throw new Error('HTTP ' + res.status);
      state.primary = await res.json();
      renderMetrics(state.primary.summary);
      renderTable();
    } catch (err) {
      $('resultsSummary').textContent = `索引加载失败：${err.message}`;
    }
  }

  boot();
})();
