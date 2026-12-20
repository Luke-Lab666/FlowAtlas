(() => {
  const PAGE_SIZE = 50;
  const VIEWS = ['bundles', 'surge', 'exact', 'specific', 'regions'];
  const VIEW_LABELS = {
    all: '全库结果',
    bundles: '聚合包',
    surge: '主库服务',
    exact: '精确版',
    specific: '细分版',
    regions: '地区 IP',
  };
  const VIEW_NOTES = {
    all: '正在跨全部五个视图搜索（结果已标注来源视图与类型）。点击上方任意视图标签可收窄范围。',
    bundles: '聚合包从主库已补证规则自动编译、去重并折叠相邻 IP。纯域名聚合包优先复制 DOMAIN-SET（省内存）；含官方服务 IP 的包仅用 RULE-SET。',
    surge: '主库按 23 个业务场景划分原子规则，全部为 RULE-SET 格式，包含精确主机、域名后缀与带 no-resolve 的第一方官方服务 IP。',
    exact: '精确版仅保留明确核对的单个主机（RULE-SET 格式），不匹配未列出的子域或动态节点。',
    specific: '细分版提取自已补证主库的单一业务主机（RULE-SET 格式），须排在主配置对应聚合包或主库之前方可单独生效。',
    regions: 'APNIC 地区分配网段（RULE-SET 格式）。复制引用已附带 no-resolve，请放于主配置 [Rule] 末尾做兜底。',
  };

  const state = {
    primary: null,
    extra: null,
    extraPromise: null,
    view: 'bundles',
    viewBeforeSearch: 'bundles',
    pinnedViewDuringSearch: false,
    category: 'all',
    filter: 'all',
    query: '',
    renderedCount: PAGE_SIZE,
    currentVisible: [],
    activeItem: null,
    inFileQuery: '',
    filteredLines: [],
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
    toastTimer = setTimeout(() => { el.hidden = true; }, 2200);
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

  function syncSearchPlaceholder() {
    const input = $('searchInput');
    const isMobile = window.matchMedia && window.matchMedia('(max-width: 680px)').matches;
    input.placeholder = isMobile
      ? '搜服务名、域名或 IP'
      : '按 / 搜索服务名、域名、IP 或中文名（跨全部视图匹配）';
  }

  function updateScrollFade(wrapId, scrollerEl) {
    const wrap = $(wrapId);
    if (!wrap || !scrollerEl) return;
    const maxScroll = scrollerEl.scrollWidth - scrollerEl.clientWidth;
    if (maxScroll <= 2) {
      wrap.classList.remove('can-scroll-left', 'can-scroll-right');
      return;
    }
    wrap.classList.toggle('can-scroll-left', scrollerEl.scrollLeft > 2);
    wrap.classList.toggle('can-scroll-right', scrollerEl.scrollLeft < maxScroll - 2);
  }

  function bindScrollFades() {
    const pairs = [
      ['tabsWrap', $('viewTabs')],
      ['catWrap', $('categoryList')],
    ];
    for (const [wrapId, el] of pairs) {
      el.addEventListener('scroll', () => updateScrollFade(wrapId, el), { passive: true });
    }
    window.addEventListener('resize', () => {
      syncSearchPlaceholder();
      for (const [wrapId, el] of pairs) updateScrollFade(wrapId, el);
    });
  }

  function buildUrl() {
    const params = new URLSearchParams();
    if (state.view && state.view !== 'bundles') params.set('view', state.view);
    if (state.query.trim()) params.set('q', state.query.trim());
    if (state.category && state.category !== 'all') params.set('cat', state.category);
    if (state.filter && state.filter !== 'all') params.set('filter', state.filter);
    if (state.activeItem) params.set('rule', state.activeItem.id);
    const qs = params.toString();
    return qs ? `${window.location.pathname}?${qs}` : window.location.pathname;
  }

  function syncUrl(push = false) {
    const target = buildUrl();
    const current = window.location.pathname + window.location.search;
    if (target === current) return;
    if (push) {
      window.history.pushState(null, '', target);
    } else {
      window.history.replaceState(null, '', target);
    }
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
    if (view === 'all') {
      return [
        ...state.primary.bundles,
        ...state.primary.surge,
        ...(state.extra ? state.extra.exact : []),
        ...(state.extra ? state.extra.specific : []),
        ...state.primary.regions,
      ];
    }
    return [];
  }

  function policyForItem(item) {
    return item.example.includes(',DIRECT') ? 'DIRECT' : 'PROXY';
  }

  function domainSetLine(item, useRaw = false) {
    if (!item.hasDomainSet || !item.domainSetUrl) return null;
    const target = useRaw ? item.domainSetUrl : (item.domainSetMirrorUrl || item.domainSetUrl);
    return `DOMAIN-SET,${target},${policyForItem(item)}`;
  }

  function ruleSetLine(item, useRaw = false) {
    const target = useRaw ? item.rawUrl : (item.mirrorUrl || item.rawUrl);
    const policy = policyForItem(item);
    if (item.view === 'regions') {
      return `RULE-SET,${target},${policy},no-resolve`;
    }
    return `RULE-SET,${target},${policy}`;
  }

  function buildDailyCombo(useRaw = false) {
    const prefix = useRaw
      ? 'https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/'
      : ((state.primary && state.primary.summary && state.primary.summary.listMirrorBase)
        || 'https://luke-lab666.github.io/FlowAtlas/lists/');
    const label = useRaw ? 'GitHub Raw 备选' : 'Pages 镜像（默认）';
    return [
      `# FlowAtlas 日常主力组合（10 条 · ${label}，请将策略名改为你的策略组）`,
      `# 1. 可选细分规则（须排在对应聚合包或主库之前）`,
      `RULE-SET,${prefix}Specific/Apple/SystemRecovery.list,DIRECT`,
      `# 2. 高频海外纯域名聚合包（DOMAIN-SET，与下方 China-Direct 互斥无重叠）`,
      `DOMAIN-SET,${prefix}Bundles/DomainSet/AI-Global.list,PROXY_AI`,
      `DOMAIN-SET,${prefix}Bundles/DomainSet/Streaming-Global.list,PROXY_MEDIA`,
      `DOMAIN-SET,${prefix}Bundles/DomainSet/Developer.list,PROXY`,
      `DOMAIN-SET,${prefix}Bundles/DomainSet/Game-Global.list,PROXY_GAME`,
      `# 3. 含第一方官方 IP 的聚合包（RULE-SET，文件内 IP 已附 no-resolve 且网段已折叠）`,
      `RULE-SET,${prefix}Bundles/RuleSet/Social-Global.list,PROXY`,
      `# 4. 跨区生态（按需选 DIRECT 或代理策略组）`,
      `DOMAIN-SET,${prefix}Bundles/DomainSet/Apple.list,DIRECT`,
      `DOMAIN-SET,${prefix}Bundles/DomainSet/Microsoft.list,DIRECT`,
      `# 5. 国内直连总包（已含 Streaming-CN / AI-CN / Game-CN，勿重复叠加）`,
      `DOMAIN-SET,${prefix}Bundles/DomainSet/China-Direct.list,DIRECT`,
      `# 6. 地区 IP 放主配置 [Rule] 末尾做兜底（带 no-resolve；如需域名解析兜底可去掉 ,no-resolve）`,
      `RULE-SET,${prefix}Regions/APNIC/CN.list,DIRECT,no-resolve`,
    ].join('\n');
  }

  function renderTypeBadges(item) {
    const out = [];
    if (item.format === 'DOMAIN-SET') {
      out.push('<span class="badge badge-accent">DOMAIN-SET</span>');
    } else {
      out.push('<span class="badge">RULE-SET</span>');
    }
    if (item.hasIp) {
      out.push('<span class="badge badge-accent">含官方 IP</span>');
    }
    return out.join('');
  }

  function renderHeaderMeta(summary) {
    $('mBundles').textContent = summary.bundleRuleSetCount.toLocaleString();
    $('mSurge').textContent = summary.surgeFileCount.toLocaleString();
    $('mRules').textContent = summary.surgeRuleCount.toLocaleString();
    $('mRegions').textContent = summary.regionFileCount.toLocaleString();
    $('versionTag').textContent = `${summary.version} · ${summary.updatedDate}`;

    if (summary.latestAudit && summary.latestAudit.url) {
      const link = $('latestAuditLink');
      link.href = summary.latestAudit.url;
      link.textContent = `最新核验 (${summary.latestAudit.name})`;
    }
  }

  function renderRecommended() {
    const ids = (state.primary && state.primary.summary && state.primary.summary.recommendedIds) || [];
    const byId = new Map(state.primary.bundles.map((b) => [b.id, b]));
    const items = ids.map((id) => byId.get(id)).filter(Boolean);
    $('recCount').textContent = `${items.length} 个精选`;

    $('recommendedGrid').innerHTML = items.map((item) => {
      const desc = item.shortDesc || item.scenario;
      const actionsHtml = item.hasDomainSet
        ? `
          <button type="button" class="btn btn-primary btn-sm" data-copy-ds="${escapeHtml(item.id)}">复制 DOMAIN-SET 引用（推荐，省内存）</button>
          <div class="rec-secondary-row">
            <button type="button" class="btn btn-sm" data-copy-rs="${escapeHtml(item.id)}">复制 RULE-SET 引用</button>
            <button type="button" class="btn btn-sm" data-view-rule="${escapeHtml(item.id)}">查看规则</button>
          </div>
        `
        : `
          <button type="button" class="btn btn-primary btn-sm" data-copy-rs="${escapeHtml(item.id)}">复制 RULE-SET 引用</button>
          <div class="rec-secondary-row is-single">
            <button type="button" class="btn btn-sm" data-view-rule="${escapeHtml(item.id)}">查看规则</button>
          </div>
        `;
      return `
        <article class="rec-card" data-rec-id="${escapeHtml(item.id)}">
          <div>
            <div class="rec-card-top">
              <h3 class="rec-card-title">${escapeHtml(item.title)}</h3>
              <span class="rec-card-meta">${item.count} 条</span>
            </div>
            <div class="rec-card-badges">${renderTypeBadges(item)}</div>
            <p class="rec-card-desc">${escapeHtml(desc)}</p>
          </div>
          <div class="rec-card-actions">${actionsHtml}</div>
        </article>
      `;
    }).join('');
    $('comboSnippet').textContent = buildDailyCombo(false);
  }

  function syncRecommendedVisibility() {
    const searching = Boolean(state.query.trim()) || state.filter !== 'all';
    $('recommendedSection').hidden = searching;
    $('searchKbd').hidden = Boolean(state.query);
  }

  function matchSingleView(rawItems) {
    const q = state.query.trim().toLowerCase();
    const matched = [];
    for (const item of rawItems) {
      if (state.filter === 'ip' && !item.hasIp) continue;
      if (state.filter === 'stale' && (!item.staleHosts || item.staleHosts.length === 0)) continue;

      let matchedRule = null;
      if (q) {
        const hay = `${item.title} ${item.name} ${item.subtitle} ${item.categoryLabel} ${item.scenario}`.toLowerCase();
        matchedRule = item.rules.find((r) => r.toLowerCase().includes(q)) || null;
        if (!hay.includes(q) && !matchedRule) continue;
      }
      matched.push({ item, matchedRule });
    }
    return matched;
  }

  function computeAllViewMatches() {
    const byView = {};
    let totalAll = 0;
    for (const v of VIEWS) {
      const hits = matchSingleView(itemsForView(v));
      byView[v] = hits;
      totalAll += hits.length;
    }
    return { byView, totalAll };
  }

  function syncTabUI(byView, totalAll) {
    const hasQuery = Boolean(state.query.trim());
    const tabAll = $('tabAll');
    tabAll.hidden = !hasQuery && state.view !== 'all';

    const summary = state.primary.summary;
    const baseCounts = {
      bundles: summary.bundleRuleSetCount,
      surge: summary.surgeFileCount,
      exact: summary.exactFileCount,
      specific: summary.specificFileCount,
      regions: summary.regionFileCount,
    };

    document.querySelectorAll('#viewTabs .tab').forEach((btn) => {
      const v = btn.dataset.view;
      const active = v === state.view;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-selected', String(active));
      const countEl = btn.querySelector('[data-count]');
      if (!countEl) return;
      if (v === 'all') {
        countEl.textContent = totalAll;
      } else if (hasQuery || state.filter !== 'all') {
        if ((v === 'exact' || v === 'specific') && !state.extra) {
          countEl.textContent = '…';
        } else {
          countEl.textContent = byView[v].length;
        }
      } else {
        countEl.textContent = baseCounts[v];
      }
    });
    updateScrollFade('tabsWrap', $('viewTabs'));
  }

  function renderCategories(allMatching) {
    const counts = new Map();
    const labels = new Map();
    const useViewAsCat = state.view === 'all';
    for (const { item } of allMatching) {
      const key = useViewAsCat ? item.view : item.category;
      const label = useViewAsCat ? VIEW_LABELS[item.view] : item.categoryLabel;
      counts.set(key, (counts.get(key) || 0) + 1);
      labels.set(key, label);
    }

    if (state.category !== 'all' && !counts.has(state.category)) {
      state.category = 'all';
    }

    const list = $('categoryList');
    const entries = [['all', useViewAsCat ? '全部视图' : '全部分类', allMatching.length]];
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
    requestAnimationFrame(() => updateScrollFade('catWrap', list));
  }

  function renderRowHtml({ item, matchedRule }, showViewBadge) {
    const badges = [];
    if (showViewBadge) {
      badges.push(`<span class="badge badge-view">${escapeHtml(VIEW_LABELS[item.view])}</span>`);
    }
    badges.push(`<span class="badge">${escapeHtml(item.categoryLabel)}</span>`);
    if (item.hasIp) badges.push('<span class="badge badge-accent">含官方 IP</span>');
    if (item.staleHosts && item.staleHosts.length) {
      badges.push(`<span class="badge badge-warn">暂未解析 ${item.staleHosts.length}</span>`);
    }
    const matchHtml = matchedRule
      ? `<div class="row-match">命中：${escapeHtml(matchedRule)}</div>`
      : '';
    const formatBadge = item.format === 'DOMAIN-SET'
      ? '<span class="badge badge-accent">DOMAIN-SET</span>'
      : '<span class="badge">RULE-SET</span>';
    const actionsHtml = item.hasDomainSet
      ? `
        <button type="button" class="btn btn-sm btn-primary" data-copy-ds="${escapeHtml(item.id)}" title="复制 DOMAIN-SET 引用（推荐，省内存）">复制 DOMAIN-SET</button>
        <button type="button" class="btn btn-sm" data-copy-rs="${escapeHtml(item.id)}">复制 RULE-SET</button>
        <a class="btn btn-sm" href="${escapeHtml(item.domainSetMirrorUrl || item.mirrorUrl)}" target="_blank" rel="noopener" data-stop="1">原文</a>
      `
      : `
        <button type="button" class="btn btn-sm btn-primary" data-copy-rs="${escapeHtml(item.id)}">复制 RULE-SET</button>
        <a class="btn btn-sm" href="${escapeHtml(item.mirrorUrl || item.rawUrl)}" target="_blank" rel="noopener" data-stop="1">原文</a>
      `;
    return `
      <tr data-id="${escapeHtml(item.id)}" tabindex="0">
        <td class="col-title">
          <div class="row-head">
            <span class="row-title">${escapeHtml(item.title)}</span>
            ${badges.join('')}
          </div>
          <div class="row-path">${escapeHtml(item.subtitle)}</div>
          <p class="row-scenario">${escapeHtml(item.scenario)}</p>
          ${matchHtml}
        </td>
        <td class="col-format">
          ${formatBadge}
        </td>
        <td class="col-count">
          <span class="count-num">${item.count.toLocaleString()}</span>
        </td>
        <td class="col-actions">
          <div class="row-actions">${actionsHtml}</div>
        </td>
      </tr>
    `;
  }

  function renderPageRows(reset = true) {
    const tbody = $('ruleTbody');
    const visible = state.currentVisible;
    const showViewBadge = state.view === 'all';
    const sliceEnd = Math.min(state.renderedCount, visible.length);

    if (reset) {
      tbody.innerHTML = visible.slice(0, sliceEnd).map((entry) => renderRowHtml(entry, showViewBadge)).join('');
    } else {
      const start = tbody.children.length;
      if (start < sliceEnd) {
        tbody.insertAdjacentHTML(
          'beforeend',
          visible.slice(start, sliceEnd).map((entry) => renderRowHtml(entry, showViewBadge)).join('')
        );
      }
    }

    const bar = $('loadMoreBar');
    if (sliceEnd < visible.length) {
      const remain = visible.length - sliceEnd;
      const nextStep = Math.min(PAGE_SIZE, remain);
      bar.hidden = false;
      $('loadMoreInfo').textContent = `已显示 ${sliceEnd} / ${visible.length} 份规则集`;
      $('loadMoreBtn').textContent = `加载更多 ${nextStep} 份`;
    } else {
      bar.hidden = true;
    }
  }

  function renderTable({ resetPaging = true, syncHistory = true } = {}) {
    if (resetPaging) state.renderedCount = PAGE_SIZE;
    syncRecommendedVisibility();
    $('viewNote').textContent = VIEW_NOTES[state.view] || '';

    const { byView, totalAll } = computeAllViewMatches();
    syncTabUI(byView, totalAll);

    const allMatching = state.view === 'all'
      ? VIEWS.flatMap((v) => byView[v])
      : byView[state.view];

    renderCategories(allMatching);

    const visible = state.category === 'all'
      ? allMatching
      : allMatching.filter(({ item }) => (state.view === 'all' ? item.view : item.category) === state.category);

    state.currentVisible = visible;
    const totalRules = visible.reduce((sum, { item }) => sum + item.count, 0);
    const scopeText = state.view === 'all' ? '全库匹配' : VIEW_LABELS[state.view];
    $('resultsSummary').textContent = `${scopeText} · ${visible.length} 份规则集 · 合计 ${totalRules.toLocaleString()} 条规则`;

    const wrap = $('ruleTable').closest('.rule-table-wrap');
    const empty = $('emptyState');

    if (visible.length === 0) {
      $('ruleTbody').innerHTML = '';
      wrap.hidden = true;
      $('loadMoreBar').hidden = true;
      empty.hidden = false;

      const others = VIEWS.filter((v) => v !== state.view && byView[v].length > 0);
      const otherBox = $('otherViewHits');
      if (others.length > 0) {
        const sumOthers = others.reduce((acc, v) => acc + byView[v].length, 0);
        $('emptyTitle').textContent = `当前视图（${VIEW_LABELS[state.view]}）无匹配结果`;
        $('emptyDesc').textContent = `其他视图共找到 ${sumOthers} 份匹配，点击可直接切换：`;
        otherBox.hidden = false;
        otherBox.innerHTML = others.map((v) => `
          <button type="button" class="btn btn-primary" data-jump-view="${v}">
            ${escapeHtml(VIEW_LABELS[v])}（${byView[v].length}）
          </button>
        `).join('');
      } else {
        $('emptyTitle').textContent = '当前条件下没有匹配的规则';
        $('emptyDesc').textContent = '尝试缩短关键词、切换到其他视图，或清空筛选条件。';
        otherBox.hidden = true;
        otherBox.innerHTML = '';
      }
    } else {
      wrap.hidden = false;
      empty.hidden = true;
      renderPageRows(true);
    }

    if (syncHistory) syncUrl(false);
  }

  function findItemById(id) {
    for (const view of VIEWS) {
      const found = itemsForView(view).find((x) => x.id === id);
      if (found) return found;
    }
    return null;
  }

  function copyDomainSet(item, useRaw = false) {
    const line = domainSetLine(item, useRaw);
    if (!line) return;
    const src = useRaw ? 'GitHub Raw' : 'Pages 镜像';
    copyText(line, `已复制 ${item.name} 的 DOMAIN-SET 引用（${src}）`);
  }

  function copyRuleSet(item, useRaw = false) {
    const line = ruleSetLine(item, useRaw);
    const src = useRaw ? 'GitHub Raw' : 'Pages 镜像';
    const note = item.view === 'regions' ? '，已附带 no-resolve，请放 [Rule] 末尾' : '';
    copyText(line, `已复制 ${item.name} 的 RULE-SET 引用（${src}${note}）`);
  }

  function updateCopyButtons(item, matchedCount) {
    const inQ = state.inFileQuery.trim();
    const filteredBtn = $('copyFilteredRulesBtn');
    const allBtn = $('copyAllRulesBtn');
    const totalStored = item.rules.length;

    if (inQ) {
      filteredBtn.hidden = false;
      filteredBtn.textContent = `复制筛选结果（${matchedCount} 条）`;
      filteredBtn.disabled = matchedCount === 0;
      allBtn.textContent = item.truncated
        ? `复制预览 ${totalStored} 条（未筛选）`
        : `复制全部 ${totalStored} 条（未筛选）`;
    } else {
      filteredBtn.hidden = true;
      allBtn.textContent = item.truncated
        ? `复制预览（前 ${totalStored} / 共 ${item.count.toLocaleString()} 条）`
        : `复制全部（${totalStored} 条）`;
    }
  }

  function renderDetailLines(item) {
    const highlightQ = (state.inFileQuery || state.query).trim().toLowerCase();
    const inQ = state.inFileQuery.trim().toLowerCase();
    const staleSet = new Set(item.staleHosts || []);
    const list = $('detailLines');

    const rows = [];
    const matchedLines = [];
    item.rules.forEach((line, idx) => {
      if (inQ && !line.toLowerCase().includes(inQ)) return;
      matchedLines.push(line);
      const isHit = Boolean(highlightQ) && line.toLowerCase().includes(highlightQ);
      const val = (line.split(',')[1] || '');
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

    state.filteredLines = matchedLines;
    updateCopyButtons(item, matchedLines.length);

    list.innerHTML = rows.length
      ? rows.join('')
      : '<li class="line-item"><span class="detail-text">当前文件内无匹配条目</span></li>';
  }

  function openDetail(item, { pushHistory = true } = {}) {
    state.activeItem = item;
    state.inFileQuery = '';
    $('inFileFilter').value = '';
    $('inFileFilter').hidden = item.rules.length <= 12;

    const meta = [
      `<span class="badge badge-view">${escapeHtml(VIEW_LABELS[item.view])}</span>`,
      `<span class="badge">${escapeHtml(item.categoryLabel)}</span>`,
      renderTypeBadges(item),
      `<span class="badge">${item.count.toLocaleString()} 条</span>`,
    ];
    $('detailMeta').innerHTML = meta.join('');
    $('detailTitle').textContent = item.title;
    $('detailPath').textContent = item.subtitle;

    const actionButtons = [];
    if (item.hasDomainSet) {
      actionButtons.push(
        `<button type="button" class="btn btn-primary btn-sm" id="copyDsBtn">复制 DOMAIN-SET 引用（推荐，省内存）</button>`,
        `<button type="button" class="btn btn-sm" id="copyRsBtn">复制 RULE-SET 引用</button>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.domainSetMirrorUrl)}" target="_blank" rel="noopener">DOMAIN-SET 镜像</a>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.mirrorUrl)}" target="_blank" rel="noopener">RULE-SET 镜像</a>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.domainSetUrl)}" target="_blank" rel="noopener">DOMAIN-SET Raw</a>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.rawUrl)}" target="_blank" rel="noopener">RULE-SET Raw</a>`,
        `<button type="button" class="btn btn-sm" id="copyShareLinkBtn">分享链接</button>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.githubUrl)}" target="_blank" rel="noopener">GitHub</a>`,
      );
    } else {
      actionButtons.push(
        `<button type="button" class="btn btn-primary btn-sm" id="copyRsBtn">复制 RULE-SET 引用</button>`,
        `<button type="button" class="btn btn-sm" id="copyRawRsBtn">复制 GitHub Raw 备选</button>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.mirrorUrl)}" target="_blank" rel="noopener">镜像原文</a>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.rawUrl)}" target="_blank" rel="noopener">GitHub Raw</a>`,
        `<button type="button" class="btn btn-sm" id="copyShareLinkBtn">分享链接</button>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.githubUrl)}" target="_blank" rel="noopener">GitHub</a>`,
      );
    }
    $('detailActions').innerHTML = actionButtons.join('');

    const usageNote = $('drawerUsageNote');
    if (item.view === 'regions') {
      usageNote.innerHTML = '地区 IP 复制行默认带 <code>no-resolve</code>，请粘贴到主配置 <code>[Rule]</code> 末尾做兜底，并把策略名改为你的策略组。';
    } else if (item.view === 'specific') {
      usageNote.innerHTML = '细分规则须粘贴在对应聚合包或主库之前方可单独生效，并把示例策略名改为你的策略组。';
    } else if (item.hasDomainSet) {
      usageNote.innerHTML = '纯域名聚合包同时提供 <code>DOMAIN-SET</code>（推荐，省内存）与 <code>RULE-SET</code>，对应链接不可混用；复制后写入主配置 <code>[Rule]</code> 并替换策略名。';
    } else {
      usageNote.innerHTML = '复制 <code>RULE-SET</code> 引用行写入主配置 <code>[Rule]</code>，并把示例策略名替换为你的策略组名。';
    }

    if ($('copyDsBtn')) {
      $('copyDsBtn').addEventListener('click', () => copyDomainSet(item, false));
    }
    $('copyRsBtn').addEventListener('click', () => copyRuleSet(item, false));
    if ($('copyRawRsBtn')) {
      $('copyRawRsBtn').addEventListener('click', () => copyRuleSet(item, true));
    }
    $('copyShareLinkBtn').addEventListener('click', () => {
      syncUrl(false);
      copyText(window.location.href, '已复制本规则直达分享链接');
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
      truncNote.innerHTML = `该地区文件共 ${item.count.toLocaleString()} 条网段，此处展示前 ${item.rules.length} 条预览，完整列表请打开 <a href="${escapeHtml(item.mirrorUrl)}" target="_blank" rel="noopener">镜像原文</a> 或 <a href="${escapeHtml(item.rawUrl)}" target="_blank" rel="noopener">GitHub Raw</a>。`;
    } else {
      truncNote.hidden = true;
    }

    renderDetailLines(item);
    $('drawerBody').scrollTop = 0;

    $('drawerBackdrop').hidden = false;
    $('detailDrawer').classList.add('is-open');
    $('detailDrawer').setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';

    syncUrl(pushHistory);
  }

  function closeDetail({ syncHistory = true } = {}) {
    state.activeItem = null;
    $('drawerBackdrop').hidden = true;
    $('detailDrawer').classList.remove('is-open');
    $('detailDrawer').setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    if (syncHistory) syncUrl(false);
  }

  async function switchView(view, { fromUser = true, syncHistory = true } = {}) {
    state.view = view;
    state.category = 'all';
    if (fromUser) {
      if (state.query.trim()) {
        state.pinnedViewDuringSearch = view !== 'all';
      } else if (view !== 'all') {
        state.viewBeforeSearch = view;
      }
    }
    if ((view === 'all' || view === 'exact' || view === 'specific') && !state.extra) {
      $('resultsSummary').textContent = '正在加载扩展规则索引…';
      try {
        await ensureExtra();
      } catch (_) {
        $('resultsSummary').textContent = '加载失败，请刷新重试。';
        return;
      }
    }
    renderTable({ resetPaging: true, syncHistory });
  }

  async function applyUrlState() {
    const params = new URLSearchParams(window.location.search);
    const q = params.get('q') || '';
    const viewParam = params.get('view');
    const cat = params.get('cat') || 'all';
    const filter = params.get('filter') || 'all';
    const ruleId = params.get('rule') || '';

    state.query = q;
    $('searchInput').value = q;
    $('clearSearch').hidden = !q;

    state.filter = ['all', 'ip', 'stale'].includes(filter) ? filter : 'all';
    document.querySelectorAll('.filter-btn').forEach((b) => {
      b.classList.toggle('is-active', b.dataset.filter === state.filter);
    });

    const validViews = ['all', ...VIEWS];
    if (viewParam && validViews.includes(viewParam)) {
      state.view = viewParam;
      state.pinnedViewDuringSearch = Boolean(q) && viewParam !== 'all';
      if (viewParam !== 'all') state.viewBeforeSearch = viewParam;
    } else if (q) {
      state.view = 'all';
      state.pinnedViewDuringSearch = false;
    } else {
      state.view = 'bundles';
    }
    state.category = cat;

    const needsExtra = (
      state.view === 'all'
      || state.view === 'exact'
      || state.view === 'specific'
      || Boolean(q)
      || ruleId.startsWith('Exact/')
      || ruleId.startsWith('Specific/')
    );
    if (needsExtra && !state.extra) {
      await ensureExtra();
    }

    renderTable({ resetPaging: true, syncHistory: false });

    if (ruleId) {
      const target = findItemById(ruleId);
      if (target) {
        openDetail(target, { pushHistory: false });
      }
    } else if (state.activeItem) {
      closeDetail({ syncHistory: false });
    }
  }

  function setupInfiniteScroll() {
    if (!('IntersectionObserver' in window)) return;
    const observer = new IntersectionObserver((entries) => {
      if (entries.some((e) => e.isIntersecting) && state.renderedCount < state.currentVisible.length) {
        state.renderedCount += PAGE_SIZE;
        renderPageRows(false);
      }
    }, { rootMargin: '220px 0px' });
    observer.observe($('loadMoreBar'));
  }

  function bindEvents() {
    $('recommendedGrid').addEventListener('click', (e) => {
      const dsBtn = e.target.closest('[data-copy-ds]');
      if (dsBtn) {
        const item = findItemById(dsBtn.dataset.copyDs);
        if (item) copyDomainSet(item, false);
        return;
      }
      const rsBtn = e.target.closest('[data-copy-rs]');
      if (rsBtn) {
        const item = findItemById(rsBtn.dataset.copyRs);
        if (item) copyRuleSet(item, false);
        return;
      }
      const viewBtn = e.target.closest('[data-view-rule]');
      if (viewBtn) {
        const item = findItemById(viewBtn.dataset.viewRule);
        if (item) openDetail(item, { pushHistory: true });
      }
    });

    $('copyComboMirrorBtn').addEventListener('click', () => {
      copyText(buildDailyCombo(false) + '\n', '已复制 10 条日常主力配置（Pages 镜像）');
    });
    $('copyComboRawBtn').addEventListener('click', () => {
      copyText(buildDailyCombo(true) + '\n', '已复制 10 条日常主力配置（GitHub Raw 备选）');
    });

    $('viewTabs').addEventListener('click', (e) => {
      const btn = e.target.closest('.tab');
      if (btn) switchView(btn.dataset.view, { fromUser: true });
    });

    $('categoryList').addEventListener('click', (e) => {
      const btn = e.target.closest('.cat-btn');
      if (!btn) return;
      state.category = btn.dataset.cat;
      renderTable({ resetPaging: true });
    });

    document.querySelector('.filter-group').addEventListener('click', async (e) => {
      const btn = e.target.closest('.filter-btn');
      if (!btn) return;
      state.filter = btn.dataset.filter;
      document.querySelectorAll('.filter-btn').forEach((b) => {
        b.classList.toggle('is-active', b === btn);
      });
      if (state.filter !== 'all' && !state.extra) {
        await ensureExtra();
      }
      renderTable({ resetPaging: true });
    });

    const searchInput = $('searchInput');
    searchInput.addEventListener('input', async () => {
      const prevEmpty = !state.query.trim();
      state.query = searchInput.value;
      const nowEmpty = !state.query.trim();
      $('clearSearch').hidden = !state.query;

      if (!nowEmpty) {
        if (prevEmpty && !state.pinnedViewDuringSearch) {
          if (state.view !== 'all') state.viewBeforeSearch = state.view;
          state.view = 'all';
          state.category = 'all';
        }
        renderTable({ resetPaging: true });
        if (!state.extra) {
          await ensureExtra();
          renderTable({ resetPaging: true });
        }
      } else {
        state.pinnedViewDuringSearch = false;
        if (state.view === 'all') {
          state.view = state.viewBeforeSearch || 'bundles';
          state.category = 'all';
        }
        renderTable({ resetPaging: true });
      }
    });

    $('clearSearch').addEventListener('click', () => {
      searchInput.value = '';
      state.query = '';
      state.pinnedViewDuringSearch = false;
      $('clearSearch').hidden = true;
      if (state.view === 'all') {
        state.view = state.viewBeforeSearch || 'bundles';
        state.category = 'all';
      }
      renderTable({ resetPaging: true });
      searchInput.focus();
    });

    $('otherViewHits').addEventListener('click', (e) => {
      const btn = e.target.closest('[data-jump-view]');
      if (btn) switchView(btn.dataset.jumpView, { fromUser: true });
    });

    $('resetFilters').addEventListener('click', () => {
      searchInput.value = '';
      state.query = '';
      state.pinnedViewDuringSearch = false;
      if (state.view === 'all') state.view = state.viewBeforeSearch || 'bundles';
      state.category = 'all';
      state.filter = 'all';
      $('clearSearch').hidden = true;
      document.querySelectorAll('.filter-btn').forEach((b) => {
        b.classList.toggle('is-active', b.dataset.filter === 'all');
      });
      renderTable({ resetPaging: true });
    });

    $('loadMoreBtn').addEventListener('click', () => {
      state.renderedCount += PAGE_SIZE;
      renderPageRows(false);
    });

    $('showAllBtn').addEventListener('click', () => {
      state.renderedCount = state.currentVisible.length;
      renderPageRows(false);
    });

    $('ruleTbody').addEventListener('click', (e) => {
      if (e.target.closest('[data-stop]')) return;
      const dsBtn = e.target.closest('[data-copy-ds]');
      if (dsBtn) {
        e.stopPropagation();
        const item = findItemById(dsBtn.dataset.copyDs);
        if (item) copyDomainSet(item, false);
        return;
      }
      const rsBtn = e.target.closest('[data-copy-rs]');
      if (rsBtn) {
        e.stopPropagation();
        const item = findItemById(rsBtn.dataset.copyRs);
        if (item) copyRuleSet(item, false);
        return;
      }
      const row = e.target.closest('tr[data-id]');
      if (!row) return;
      const item = findItemById(row.dataset.id);
      if (item) openDetail(item, { pushHistory: true });
    });

    $('ruleTbody').addEventListener('keydown', (e) => {
      if (e.key !== 'Enter') return;
      const row = e.target.closest('tr[data-id]');
      if (!row) return;
      const item = findItemById(row.dataset.id);
      if (item) openDetail(item, { pushHistory: true });
    });

    $('closeDrawer').addEventListener('click', () => closeDetail({ syncHistory: true }));
    $('drawerBackdrop').addEventListener('click', () => closeDetail({ syncHistory: true }));

    $('copyExampleBtn').addEventListener('click', () => {
      if (state.activeItem) copyText(state.activeItem.example, '已复制 Surge 配置示例');
    });

    $('copyFilteredRulesBtn').addEventListener('click', () => {
      if (state.activeItem && state.filteredLines.length) {
        copyText(
          state.filteredLines.join('\n') + '\n',
          `已复制筛选结果（${state.filteredLines.length} 条）`
        );
      }
    });

    $('copyAllRulesBtn').addEventListener('click', () => {
      if (state.activeItem) {
        const suffix = state.inFileQuery.trim() ? '（未筛选）' : '';
        copyText(
          state.activeItem.rules.join('\n') + '\n',
          `已复制 ${state.activeItem.rules.length} 条规则${suffix}`
        );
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

    window.addEventListener('popstate', () => {
      if (state.primary) applyUrlState();
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && state.activeItem) {
        closeDetail({ syncHistory: true });
      } else if (e.key === '/' && document.activeElement !== searchInput && !state.activeItem) {
        e.preventDefault();
        searchInput.focus();
      }
    });
  }

  async function boot() {
    initTheme();
    syncSearchPlaceholder();
    bindScrollFades();
    bindEvents();
    setupInfiniteScroll();
    try {
      const res = await fetch('./data/index.json');
      if (!res.ok) throw new Error('HTTP ' + res.status);
      state.primary = await res.json();
      renderHeaderMeta(state.primary.summary);
      renderRecommended();
      await applyUrlState();
    } catch (err) {
      $('resultsSummary').textContent = `索引加载失败：${err.message}`;
    }
  }

  boot();
})();
