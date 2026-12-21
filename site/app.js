(() => {
  const PAGE_SIZE = 50;
  const assetVersion = document.currentScript ? new URL(document.currentScript.src).search : '';
  let planner;
  const VIEWS = ['bundles', 'surge', 'specific', 'regions'];
  const VIEW_LABELS = {
    all: '全库结果',
    bundles: '聚合包',
    surge: '主库服务',
    specific: '业务细分',
    regions: '地区 IP',
  };
  const VIEW_NOTES = {
    all: '正在跨全部四个视图搜索（结果已标注来源视图与类型）。点击上方任意视图标签可收窄范围。',
    bundles: '聚合包从主库已补证规则自动编译、去重并折叠相邻 IP。纯域名包有两种格式，含服务 IP 的包仅有 RULE-SET。',
    surge: '主库按 23 个业务场景收录各应用与网站的完整第一方域名及官方服务 IP（全部为 RULE-SET 格式）。',
    specific: '业务细分按需拆出下载、API、登录、推送、音视频等独立模块（RULE-SET 格式），与主库有交集，使用时排在对应主库/聚合包之前。',
    regions: 'APNIC 地区分配网段（RULE-SET 格式）。支持按完整网段或 IP 地址查找，结果表示登记地区。',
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
    lastFocusedEl: null,
    inFileQuery: '',
    filteredLines: [],
    searchSeq: 0,
  };

  function indexItems(items) {
    for (const item of items) {
      item._hay = `${item.title} ${item.name} ${item.subtitle} ${item.categoryLabel} ${item.scenario}`.toLowerCase();
    }
  }

  function canMatchRegionRule(q) {
    return /^[0-9a-f.:/,-]+$/.test(q) || 'ip-cidr6'.includes(q) || q.startsWith('ip-cidr');
  }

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
        (document.querySelector('dialog[open]') || document.body).appendChild(area);
        area.select();
        const copied = document.execCommand('copy');
        area.remove();
        if (!copied) throw new Error('copy unavailable');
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
    const meta = $('colorSchemeMeta');
    if (meta) meta.content = isDark ? 'dark' : 'only light';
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
    const safeQuery = ruleMatcher.shareable(state.query);
    if (safeQuery) params.set('q', safeQuery);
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
      state.extraPromise = fetch('./data/extra.json' + assetVersion)
        .then((res) => {
          if (!res.ok) throw new Error('HTTP ' + res.status);
          return res.json();
        })
        .then((data) => {
          if (state.primary.summary.commit && state.primary.summary.commit !== data.commit) {
            throw new Error('目录版本已更新，请刷新页面');
          }
          // Index split files once and reuse their lines for combined views.
          for (const item of state.primary.regions) {
            const files = data.networks;
            const base = item.id.slice(0, -5);
            item.fullRules = files[item.id] || [
              ...files[base + '-IPv4.list'], ...files[base + '-IPv6.list'],
            ];
            if (item.fullRules.length !== item.count) throw new Error('地区索引与目录版本不一致');
          }
          indexItems(data.specific);
          state.extra = data;
          return data;
        }).catch((error) => {
          state.extraPromise = null;
          $('resultsSummary').textContent = '扩展索引加载失败，请重新搜索。';
          throw error;
        });
    }
    return state.extraPromise;
  }

  function itemsForView(view) {
    if (!state.primary) return [];
    if (view === 'bundles') return state.primary.bundles;
    if (view === 'surge') return state.primary.surge;
    if (view === 'regions') return state.primary.regions;
    if (view === 'specific') return state.extra ? state.extra.specific : [];
    if (view === 'all') {
      return [
        ...state.primary.bundles,
        ...state.primary.surge,
        ...(state.extra ? state.extra.specific : []),
        ...state.primary.regions,
      ];
    }
    return [];
  }

  function renderTypeBadges(item) {
    const out = [];
    if (item.format === 'DOMAIN-SET') {
      out.push('<span class="badge badge-accent">DOMAIN-SET</span>');
    } else {
      out.push('<span class="badge">RULE-SET</span>');
    }
    if (item.hasIp && item.view !== 'regions') {
      out.push('<span class="badge badge-accent">含官方 IP</span>');
    }
    return out.join('');
  }

  function renderHeaderMeta(summary) {
    $('mBundles').textContent = summary.bundleRuleSetCount.toLocaleString();
    $('mSurge').textContent = summary.surgeFileCount.toLocaleString();
    $('mRules').textContent = summary.surgeRuleCount.toLocaleString();
    $('mRegions').textContent = summary.regionFileCount.toLocaleString();
    $('versionTag').textContent = `${summary.version} · ${summary.revision || "源码包"} · ${summary.updatedDate}`;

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
          <button type="button" class="btn btn-primary btn-sm" data-copy-ds="${escapeHtml(item.id)}">复制 DOMAIN-SET 地址</button>
          <div class="rec-secondary-row">
            <button type="button" class="btn btn-sm" data-copy-rs="${escapeHtml(item.id)}">复制 RULE-SET 地址</button>
            <button type="button" class="btn btn-sm" data-view-rule="${escapeHtml(item.id)}">查看规则</button>
          </div>
        `
        : `
          <button type="button" class="btn btn-primary btn-sm" data-copy-rs="${escapeHtml(item.id)}">复制 RULE-SET 地址</button>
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
          <div class="rec-card-actions">${actionsHtml}<button class="btn btn-sm" data-plan="${escapeHtml(item.id)}">加入配置</button></div>
        </article>
      `;
    }).join('');
    const pairs = state.primary.summary.overlaps;
    $('overlapCount').textContent = pairs.length + ' 对交集，其中 ' + pairs.filter(p => !p.files.length).length + ' 对无共同来源';
    $('overlapList').innerHTML = [...pairs].sort((a,b) => a.files.length - b.files.length).map(p => {
      const names = p.files.map(path => escapeHtml(path.slice(6, -5))).join('、');
      const a = escapeHtml(p.a), b = escapeHtml(p.b);
      const examples = (p.examples || []).map(escapeHtml).join('、');
      return `<li><details><summary>${a} / ${b} · ${escapeHtml(p.relation)} · ${names ? '共同来源 ' + p.files.length + ' 份' : '跨来源'}</summary>
        ${a} 在前可覆盖 ${b} 的 ${p.bCovered}/${p.bTotal} 条。反向覆盖 ${p.aCovered}/${p.aTotal} 条。
        <br>交集示例　<code>${examples}</code>${names ? '<br>共同来源　' + names : ''}</details></li>`;
    }).join('');
  }

  function syncRecommendedVisibility() {
    const searching = Boolean(state.query.trim()) || state.filter !== 'all';
    $('recommendedSection').hidden = searching;
    $('searchKbd').hidden = Boolean(state.query);
  }

  function matchSingleView(rawItems, viewName) {
    const rawQ = state.query.trim().toLowerCase();
    const normQ = ruleMatcher.normalize ? ruleMatcher.normalize(rawQ) : rawQ;
    const matches = ruleMatcher(rawQ);
    const asTarget = ruleMatcher.isTarget(rawQ);
    const isRegions = viewName === 'regions';
    const scanRegionRules = !isRegions || !normQ || canMatchRegionRule(normQ);
    const splitRegionHits = isRegions && normQ && scanRegionRules ? new Map() : null;
    const matched = [];
    for (const item of rawItems) {
      if (state.filter === 'ip' && !item.hasIp) continue;
      if (state.filter === 'stale' && (!item.staleHosts || item.staleHosts.length === 0)) continue;

      let matchedRule = null;
      if (rawQ) {
        const hay = item._hay || `${item.title} ${item.name} ${item.subtitle} ${item.categoryLabel} ${item.scenario}`.toLowerCase();
        if (isRegions) {
          if (scanRegionRules) {
            if (item.id.includes('-IPv')) {
              matchedRule = (item.fullRules || item.rules).find(matches) || null;
              if (splitRegionHits) splitRegionHits.set(item.id, matchedRule);
            } else {
              const base = item.id.slice(0, -5);
              const v4Key = base + '-IPv4.list';
              const v6Key = base + '-IPv6.list';
              if (splitRegionHits && splitRegionHits.has(v4Key) && splitRegionHits.has(v6Key)) {
                matchedRule = splitRegionHits.get(v4Key) || splitRegionHits.get(v6Key) || null;
              } else {
                matchedRule = (item.fullRules || item.rules).find(matches) || null;
              }
            }
          }
        } else {
          matchedRule = (item.fullRules || item.rules).find(matches) || null;
        }
        const hayHit = hay.includes(rawQ) || (normQ && normQ !== rawQ && hay.includes(normQ));
        if (!matchedRule && ((asTarget && !normQ.endsWith('.list')) || !hayHit)) continue;
      }
      matched.push({ item, matchedRule });
    }
    return matched;
  }

  function computeAllViewMatches() {
    const byView = {};
    let totalAll = 0;
    for (const v of VIEWS) {
      const hits = matchSingleView(itemsForView(v), v);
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
        if (v === 'specific' && !state.extra) {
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
    if (item.shared?.length) badges.push('<span class="badge badge-warn">共享后缀</span>');
    if (item.hasIp && item.view !== 'regions') badges.push('<span class="badge badge-accent">含官方 IP</span>');
    if (item.staleHosts && item.staleHosts.length) {
      badges.push(`<span class="badge badge-warn">DNS 复查 ${item.staleHosts.length}</span>`);
    }
    const matchHtml = matchedRule
      ? `<div class="row-match">${ruleMatcher.isTarget(state.query) ? '命中' : '包含文本'}：${escapeHtml(matchedRule)}</div>`
      : '';
    const formatBadge = item.format === 'DOMAIN-SET'
      ? '<span class="badge badge-accent">DOMAIN-SET</span>'
      : '<span class="badge">RULE-SET</span>';
    const actionsHtml = item.hasDomainSet
      ? `
        <button type="button" class="btn btn-sm btn-primary" data-copy-ds="${escapeHtml(item.id)}" title="复制 DOMAIN-SET 地址">复制 DOMAIN-SET</button>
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
          <div class="row-actions">${actionsHtml}<button class="btn btn-sm" data-stop="1" data-plan="${escapeHtml(item.id)}">加入配置</button></div>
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
    const line = useRaw ? item.domainSetUrl : item.domainSetMirrorUrl;
    if (!line) return;
    const src = useRaw ? 'GitHub Raw' : 'Pages 镜像';
    copyText(line, `已复制 ${item.name} 的 DOMAIN-SET 地址（${src}）`);
  }

  function copyRuleSet(item, useRaw = false) {
    const line = useRaw ? item.rawUrl : item.mirrorUrl;
    const src = useRaw ? 'GitHub Raw' : 'Pages 镜像';
    copyText(line, `已复制 ${item.name} 的 RULE-SET 地址（${src}）`);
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
    const matches = ruleMatcher(inQ);
    const highlight = ruleMatcher(highlightQ);
    const lines = inQ && item.fullRules ? item.fullRules : item.rules;
    lines.forEach((line, idx) => {
      if (inQ && !matches(line)) return;
      matchedLines.push(line);
      if (item.truncated && matchedLines.length > 40) return;
      const isHit = Boolean(highlightQ) && highlight(line);
      const val = (line.split(',')[1] || '');
      const isStale = staleSet.has(val);
      rows.push(`
        <li class="line-item${isHit ? ' is-hit' : ''}">
          <div class="line-left">
            <span class="line-no">${idx + 1}</span>
            <code class="line-code">${escapeHtml(line)}</code>
            ${isStale ? '<span class="badge badge-warn">DNS 复查</span>' : ''}
          </div>
          <button type="button" class="line-copy" data-copy-line="${escapeHtml(line)}">复制</button>
        </li>
      `);
    });

    if (matchedLines.length > rows.length) {
      rows.push(`<li class="line-item">共 ${matchedLines.length} 条匹配，预览前 40 条。复制筛选结果可取得全部匹配。</li>`);
    }
    state.filteredLines = matchedLines;
    updateCopyButtons(item, matchedLines.length);

    list.innerHTML = rows.length
      ? rows.join('')
      : '<li class="line-item"><span class="detail-text">当前文件内无匹配条目</span></li>';
  }

  function openDetail(item, { pushHistory = true } = {}) {
    if (!state.activeItem && document.activeElement instanceof HTMLElement) {
      state.lastFocusedEl = document.activeElement;
    }
    state.activeItem = item;
    const q = state.query.trim().toLowerCase();
    state.inFileQuery = q && item.truncated && item.fullRules?.some(ruleMatcher(q)) ? q : '';
    $('inFileFilter').value = state.inFileQuery;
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
        `<button type="button" class="btn btn-primary btn-sm" id="copyDsBtn">复制 DOMAIN-SET 地址</button>`,
        `<button type="button" class="btn btn-sm" id="copyRsBtn">复制 RULE-SET 地址</button>`,
        `<button type="button" class="btn btn-sm" id="copyRawDsBtn">复制 Raw 备选</button>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.domainSetMirrorUrl)}" target="_blank" rel="noopener">DOMAIN-SET 原文</a>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.mirrorUrl)}" target="_blank" rel="noopener">RULE-SET 原文</a>`,
        `<button type="button" class="btn btn-sm" id="copyShareLinkBtn">分享链接</button>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.githubUrl)}" target="_blank" rel="noopener">GitHub</a>`,
      );
    } else {
      actionButtons.push(
        `<button type="button" class="btn btn-primary btn-sm" id="copyRsBtn">复制 RULE-SET 地址</button>`,
        `<button type="button" class="btn btn-sm" id="copyRawRsBtn">复制 Raw 备选</button>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.mirrorUrl)}" target="_blank" rel="noopener">镜像原文</a>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.rawUrl)}" target="_blank" rel="noopener">GitHub Raw</a>`,
        `<button type="button" class="btn btn-sm" id="copyShareLinkBtn">分享链接</button>`,
        `<a class="btn btn-sm" href="${escapeHtml(item.githubUrl)}" target="_blank" rel="noopener">GitHub</a>`,
      );
    }
    actionButtons.unshift(`<button type="button" class="btn btn-sm" data-plan="${escapeHtml(item.id)}">加入配置</button>`);
    $('detailActions').innerHTML = actionButtons.join('');

    $('drawerUsageNote').textContent = item.hasDomainSet
      ? '复制按钮只复制对应格式的 URL（完整镜像与 GitHub Raw 地址见下方清单）。正文按 RULE-SET 格式展示。'
      : '此文件使用 RULE-SET 格式。复制按钮只复制订阅 URL。';

    if ($('copyDsBtn')) {
      $('copyDsBtn').addEventListener('click', () => copyDomainSet(item, false));
    }
    if ($('copyRawDsBtn')) {
      $('copyRawDsBtn').addEventListener('click', () => copyDomainSet(item, true));
    }
    $('copyRsBtn').addEventListener('click', () => copyRuleSet(item, false));
    if ($('copyRawRsBtn')) {
      $('copyRawRsBtn').addEventListener('click', () => copyRuleSet(item, true));
    }
    $('copyShareLinkBtn').addEventListener('click', () => {
      syncUrl(false);
      const share = new URL(window.location.href);
      share.searchParams.delete('q');
      share.hash = '';
      copyText(share.href, '已复制本规则直达分享链接');
    });

    const shared = item.view === 'bundles' ? state.primary.summary.overlaps
      .filter((pair) => pair.a === item.name || pair.b === item.name)
      .map((pair) => {
        const isA = pair.a === item.name;
        return `${isA ? pair.b : pair.a}（该包排在前面时覆盖本包 ${isA ? pair.aCovered : pair.bCovered}/${item.count} 条）`;
      }) : [];
    $('detailScenario').textContent = item.scenario + (shared.length ? ' 匹配交集涉及 ' + shared.join('、') + '。' : '');
    if (item.shared?.length) {
      $('detailScenario').textContent += ' ' + item.shared.map(h => h+' · '+state.primary.summary.sharedReview[h]).join(' ');
    }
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
      truncNote.innerHTML = `该地区文件共 ${item.count.toLocaleString()} 条网段，筛选会检索完整文件。未筛选时展示前 ${item.rules.length} 条预览，完整列表请打开 <a href="${escapeHtml(item.mirrorUrl)}" target="_blank" rel="noopener">镜像原文</a> 或 <a href="${escapeHtml(item.rawUrl)}" target="_blank" rel="noopener">GitHub Raw</a>。`;
    } else {
      truncNote.hidden = true;
    }

    renderDetailLines(item);
    $('drawerBody').scrollTop = 0;

    $('drawerBackdrop').hidden = false;
    $('detailDrawer').classList.add('is-open');
    $('detailDrawer').setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';

    if (q && !state.inFileQuery) {
      requestAnimationFrame(() => {
        const firstHit = $('detailLines').querySelector('.is-hit');
        if (firstHit) firstHit.scrollIntoView({ block: 'center' });
      });
    }

    $('closeDrawer').focus({ preventScroll: true });
    syncUrl(pushHistory);
  }

  function closeDetail({ syncHistory = true } = {}) {
    state.activeItem = null;
    $('drawerBackdrop').hidden = true;
    $('detailDrawer').classList.remove('is-open');
    $('detailDrawer').setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    if (state.lastFocusedEl && state.lastFocusedEl.isConnected) {
      state.lastFocusedEl.focus({ preventScroll: true });
    }
    state.lastFocusedEl = null;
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
    if ((view === 'all' || view === 'specific' || view === 'regions') && !state.extra) {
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
      || state.view === 'specific'
      || state.view === 'regions'
      || ruleId.startsWith('Regions/')
      || Boolean(q)
      || ruleId.startsWith('Specific/')
    );
    if (needsExtra && !state.extra) {
      try {
        await ensureExtra();
      } catch (_) {
        showToast('扩展索引加载失败，当前仅显示基础视图');
      }
    }

    renderTable({ resetPaging: true, syncHistory: false });

    if (ruleId) {
      const target = findItemById(ruleId);
      if (target) {
        openDetail(target, { pushHistory: false });
      } else {
        showToast(`未找到指定规则：${ruleId}`);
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
    let searchTimer = null;
    async function runSearch() {
      const seq = ++state.searchSeq;
      const nowEmpty = !state.query.trim();
      if (!nowEmpty) {
        if (!state.pinnedViewDuringSearch && state.view !== 'all') {
          state.viewBeforeSearch = state.view;
          state.view = 'all';
          state.category = 'all';
        }
        if (!state.extra) {
          $('resultsSummary').textContent = '正在加载完整索引…';
          try { await ensureExtra(); } catch (_) { return; }
          if (seq !== state.searchSeq) return;
        }
        renderTable({ resetPaging: true });
      } else {
        state.pinnedViewDuringSearch = false;
        if (state.view === 'all') {
          state.view = state.viewBeforeSearch || 'bundles';
          state.category = 'all';
        }
        renderTable({ resetPaging: true });
      }
    }

    searchInput.addEventListener('input', () => {
      state.query = searchInput.value;
      $('clearSearch').hidden = !state.query;
      clearTimeout(searchTimer);
      if (!state.query.trim()) {
        runSearch();
      } else {
        searchTimer = setTimeout(runSearch, 110);
      }
    });

    searchInput.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') {
        clearTimeout(searchTimer);
        runSearch();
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
      if (e.key !== 'Enter' || e.target.closest('button,a,input')) return;
      const row = e.target.closest('tr[data-id]');
      if (!row) return;
      const item = findItemById(row.dataset.id);
      if (item) openDetail(item, { pushHistory: true });
    });

    $('closeDrawer').addEventListener('click', () => closeDetail({ syncHistory: true }));
    $('drawerBackdrop').addEventListener('click', () => closeDetail({ syncHistory: true }));

    $('copyExampleBtn').addEventListener('click', () => {
      if (state.activeItem) copyText(state.activeItem.example, '已复制文件类型与地址清单');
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
      if ($('planner').open || e.target.closest('textarea,select')) return;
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
      const res = await fetch('./data/index.json' + assetVersion);
      if (!res.ok) throw new Error('HTTP ' + res.status);
      state.primary = await res.json();
      indexItems(state.primary.bundles);
      indexItems(state.primary.surge);
      indexItems(state.primary.regions);
      renderHeaderMeta(state.primary.summary);
      renderRecommended();
      planner = createPlanner({ ensureExtra, items: () => itemsForView('all'),
        summary: state.primary.summary, escapeHtml, copyText, showToast });
      $('openPlan').disabled = false;
      $('openPlan').onclick = () => planner.open();
      for (const link of document.querySelectorAll('[data-open]')) {
        link.onclick = () => planner.open(null, link.dataset.open);
      }
      document.addEventListener('click', event => {
        const button = event.target.closest('[data-plan]');
        if (!button) return;
        if (state.activeItem) closeDetail({ syncHistory: true });
        planner.open(button.dataset.plan);
      });
      await applyUrlState();
      if (['#planner','#trace','#migrate','#versions'].includes(location.hash)) planner.open();
    } catch (err) {
      $('resultsSummary').textContent = `索引加载失败：${err.message}`;
    }
  }

  boot();
})();
