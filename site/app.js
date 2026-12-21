// FlowAtlas Pages：规则浏览、全局搜索、详情抽屉、新手推荐、场景聚合、地区 IP 与本地日志反馈。
// 数据唯一来源于 tools/build_pages.py 生成的 data/atlas.json。
(() => {
  const $ = s => document.querySelector(s);
  const el = (tag, attrs = {}, ...kids) => {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (v == null || v === false) continue;
      if (k === 'class') n.className = v;
      else if (k.startsWith('on')) n.addEventListener(k.slice(2), v);
      else n.setAttribute(k, v === true ? '' : v);
    }
    for (const k of kids.flat()) if (k != null && k !== false) n.append(k.nodeType ? k : String(k));
    return n;
  };

  const script = document.currentScript;
  const RAW_BASE = 'https://raw.githubusercontent.com/Luke-Lab666/FlowAtlas/main/';
  const BLOB_BASE = 'https://github.com/Luke-Lab666/FlowAtlas/blob/main/';
  const TABS = ['browse', 'starter', 'scenes', 'regions', 'feedback', 'help'];
  const ROLE_ORDER = ['入口', '官方域名（含子域）', '业务主机', '接口', '账号登录', '推送', '下载更新', '统计遥测', '静态资源/CDN', '第三方 CDN/托管', '服务 IP'];
  const PAGE_SIZE = 40;

  let A = null;
  let lib = null;
  let allItems = [];
  let byId = new Map();
  let sceneBySlug = new Map();
  let sceneMembers = new Map();
  let lastResult = null;
  let feedbackKind = 'all';
  let drawerTarget = null;
  let drawerTrigger = null;
  let searchTimer = null;

  const state = {
    tab: 'browse',
    q: '',
    scene: 'all',
    facet: 'all',
    sort: 'popular',
    browseLimit: PAGE_SIZE,
    searchLimit: 50,
    open: '',
  };

  // ---------------------------------------------------------------- 主题切换
  const darkMQ = window.matchMedia('(prefers-color-scheme: dark)');
  function currentTheme() {
    const t = document.documentElement.dataset.theme;
    if (t === 'dark' || t === 'light') return t;
    return darkMQ.matches ? 'dark' : 'light';
  }
  function applyTheme(theme, persist) {
    if (theme === 'dark' || theme === 'light') {
      document.documentElement.dataset.theme = theme;
      const meta = $('#colorSchemeMeta');
      if (meta) meta.content = theme === 'dark' ? 'dark' : 'only light';
      if (persist) { try { localStorage.setItem('flowatlas-theme', theme); } catch {} }
    } else {
      delete document.documentElement.dataset.theme;
      const meta = $('#colorSchemeMeta');
      if (meta) meta.content = 'light dark';
    }
    const isDark = currentTheme() === 'dark';
    $('#themeLabel').textContent = isDark ? '浅色' : '深色';
    $('#themeToggle').setAttribute('aria-pressed', String(isDark));
  }

  // ---------------------------------------------------------------- 复制与地址
  function toast(msg) {
    const t = $('#toast');
    t.textContent = msg;
    t.classList.add('show');
    clearTimeout(toast.t);
    toast.t = setTimeout(() => t.classList.remove('show'), 1900);
  }
  async function copy(text, label) {
    try { await navigator.clipboard.writeText(text); }
    catch {
      const ta = el('textarea', {style: 'position:fixed;opacity:0'});
      ta.value = text;
      document.body.append(ta);
      ta.select();
      document.execCommand('copy');
      ta.remove();
    }
    toast(`已复制${label ? '：' + label : ''}`);
  }
  const encodeRel = rel => rel.split('/').map(encodeURIComponent).join('/');
  const url = rel => A.meta.base + encodeRel(rel);
  const rawUrl = rel => RAW_BASE + encodeRel(rel);
  const blobUrl = rel => BLOB_BASE + encodeRel(rel);
  const policy = region => (region === 'cn' ? $('#policyDirect').value : $('#policyProxy').value).trim() || (region === 'cn' ? 'DIRECT' : 'Proxy');
  const refLine = (kind, rel, pol, extra = '') => `${kind},${url(rel)},${pol}${extra}`;
  const rawRefLine = (kind, rel, pol, extra = '') => `${kind},${rawUrl(rel)},${pol}${extra}`;
  const isIpItem = item => !item.domainset;

  function primaryRef(item, region, extra = '') {
    if (item.domainset) return {kind: 'DOMAIN-SET', line: refLine('DOMAIN-SET', item.domainset, policy(region), extra)};
    return {kind: 'RULE-SET', line: refLine('RULE-SET', item.ruleset, policy(region), extra)};
  }

  function formatBadges(item, includeRegionScene = false) {
    const list = [];
    if (includeRegionScene) {
      if (item.id && item.id.startsWith('@')) list.push(el('span', {class: 'badge scene-tag'}, '共享源'));
      else if (item.scene) list.push(el('span', {class: `badge ${item.region === 'cn' ? 'scene-cn' : 'scene-tag'}`}, item.scene));
      else if (item.id) list.push(el('span', {class: 'badge scene-tag'}, '系统与网络'));
    }
    if (item.domainset) list.push(el('span', {class: 'badge fmt-ds'}, 'DOMAIN-SET'));
    else {
      list.push(el('span', {class: 'badge fmt-rs'}, 'RULE-SET'));
      const hasIp = Array.isArray(item.rules)
        ? item.rules.some(([r]) => r.startsWith('IP-CIDR'))
        : Boolean(item.ruleset);
      if (hasIp) {
        list.push(el('span', {class: 'badge fmt-ip'}, '含 IP'));
      }
    }
    return list;
  }

  function copyButtons(item, region, extra = '', compact = false) {
    const out = [];
    if (item.domainset) {
      out.push(el('button', {
        type: 'button',
        class: `btn primary${compact ? ' sm' : ''}`,
        title: '复制纯域名 DOMAIN-SET 引用（更省内存，推荐）',
        onclick: e => { e.stopPropagation(); copy(refLine('DOMAIN-SET', item.domainset, policy(region), extra), 'DOMAIN-SET 引用'); },
      }, compact ? '复制 DOMAIN-SET' : '复制 DOMAIN-SET（推荐）'));
    }
    out.push(el('button', {
      type: 'button',
      class: `btn ${item.domainset ? 'subtle' : 'primary'}${compact ? ' sm' : ''}`,
      title: item.domainset ? '复制规则行 RULE-SET 引用' : '含官方 IP，仅支持 RULE-SET 引用',
      onclick: e => { e.stopPropagation(); copy(refLine('RULE-SET', item.ruleset, policy(region), extra), 'RULE-SET 引用'); },
    }, item.domainset ? (compact ? 'RULE-SET' : '复制 RULE-SET') : (compact ? '复制 RULE-SET' : '复制 RULE-SET（含 IP）')));
    return out;
  }

  // ---------------------------------------------------------------- URL 状态同步
  function readUrl() {
    const raw = location.hash.replace(/^#/, '');
    if (!raw) return {tab: 'browse', q: '', scene: 'all', open: ''};
    if (raw.startsWith('s=')) {
      const target = decodeURIComponent(raw.slice(2));
      return {tab: 'browse', q: target, scene: 'all', open: byId.has(target) ? target : ''};
    }
    const [tabPart, queryPart = ''] = raw.split('?');
    const params = new URLSearchParams(queryPart);
    const tab = TABS.includes(tabPart) ? tabPart : (tabPart === 'search' ? 'browse' : 'browse');
    return {
      tab,
      q: params.get('q') || '',
      scene: params.get('scene') || 'all',
      open: params.get('open') || '',
    };
  }

  function writeUrl(push = false) {
    const params = new URLSearchParams();
    if (state.q) params.set('q', state.q);
    if (state.tab === 'browse' && !state.q && state.scene && state.scene !== 'all') params.set('scene', state.scene);
    if (state.open) params.set('open', state.open);
    const qs = params.toString();
    const next = `#${state.tab}${qs ? '?' + qs : ''}`;
    if (location.hash === next) return;
    if (push) history.pushState(null, '', next);
    else history.replaceState(null, '', next);
  }

  // ---------------------------------------------------------------- 首页场景速览
  function renderQuickScenes() {
    const active = A.scenes.filter(s => s.ruleset);
    $('#quickScenes').replaceChildren(...active.map((sc, idx) => {
      const region = sc.name === '国内直连' ? 'cn' : 'global';
      const members = sceneMembers.get(sc.name) || [];
      const sampleNames = members.slice(0, 6).map(m => m.name).join('、') + (members.length > 6 ? ' 等' : '');
      const hasDs = Boolean(sc.domainset);
      const subBtns = [];
      if (hasDs) {
        subBtns.push(el('button', {
          type: 'button',
          class: 'btn subtle sm',
          onclick: () => copy(refLine('RULE-SET', sc.ruleset, policy(region)), `${sc.name} RULE-SET`),
        }, 'RULE-SET'));
      }
      subBtns.push(el('button', {
        type: 'button',
        class: 'btn subtle sm',
        onclick: e => openDrawer(`scene:${sc.slug}`, null, e.currentTarget),
      }, '查看成员'));

      return el('article', {class: 'scene-card'},
        el('div', {class: 'scene-card-top'},
          el('div', {class: 'scene-card-title'},
            el('span', {class: 'order-num'}, idx + 1),
            el('h3', {}, sc.name)),
          el('span', {class: 'scene-count'}, `${sc.services} 项 · ${sc.rules} 条`)),
        el('div', {class: 'scene-badges'}, ...formatBadges(sc, false)),
        el('p', {class: 'scene-examples', title: sampleNames}, sampleNames || '点击查看所含服务'),
        el('div', {class: 'scene-card-actions'},
          el('button', {
            type: 'button',
            class: 'btn primary sm',
            onclick: () => {
              const p = primaryRef(sc, region);
              copy(p.line, `${sc.name} ${p.kind}`);
            },
          }, hasDs ? '复制 DOMAIN-SET' : '复制 RULE-SET'),
          el('div', {class: `scene-card-sub${subBtns.length === 1 ? ' single' : ''}`}, ...subBtns)));
    }));
    const cn = A.regions.find(r => r.cc === 'CN');
    if (cn && cn.files[0]) {
      const merged = cn.files[0];
      $('#quickScenes').append(el('article', {class: 'scene-card'},
        el('div', {class: 'scene-card-top'},
          el('div', {class: 'scene-card-title'},
            el('span', {class: 'order-num'}, active.length + 1),
            el('h3', {}, '地区 IP (CN)')),
          el('span', {class: 'scene-count'}, `${A.regions.length} 地区 · ${merged.prefixes.toLocaleString()} 段`)),
        el('div', {class: 'scene-badges'},
          el('span', {class: 'badge fmt-rs'}, 'RULE-SET'),
          el('span', {class: 'badge fmt-ip'}, 'no-resolve')),
        el('p', {class: 'scene-examples'}, '中国大陆、香港、澳门、台湾、日本、韩国、新加坡、澳大利亚（放 [Rule] 末尾兜底）'),
        el('div', {class: 'scene-card-actions'},
          el('button', {
            type: 'button',
            class: 'btn primary sm',
            onclick: () => copy(refLine('RULE-SET', merged.path, policy('cn'), ',no-resolve'), '中国大陆地区 IP (CN)'),
          }, '复制 CN 地区 IP'),
          el('div', {class: 'scene-card-sub single'},
            el('button', {type: 'button', class: 'btn subtle sm', onclick: () => switchTab('regions', true)}, '查看全部 8 个地区')))));
    }
  }

  // ---------------------------------------------------------------- 服务列表行
  function renderServiceRow(item, hit) {
    const isShared = item.id.startsWith('@');
    const region = isShared ? 'global' : item.region;
    const roleSummary = item.roles
      ? ROLE_ORDER.filter(r => item.roles[r]).slice(0, 3).map(r => `${r} ${item.roles[r]}`).join(' · ')
      : (isShared ? `共用者 ${item.users.length} 个` : '');
    const pref = primaryRef(item, region);

    return el('article', {class: 'service-row'},
      el('div', {
        class: 'service-main',
        tabindex: '0',
        role: 'button',
        'aria-label': `查看 ${item.name} 详情`,
        onclick: e => openDrawer(item.id, hit ? hit[0] : null, e.currentTarget),
        onkeydown: e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openDrawer(item.id, hit ? hit[0] : null, e.currentTarget); } },
      },
        el('div', {class: 'service-title-line'},
          el('span', {class: 'service-name'}, item.name),
          el('code', {class: 'service-id mono'}, item.id),
          ...formatBadges(item, true),
          item.subsets?.length ? el('span', {class: 'badge scene-tag'}, `含 ${item.subsets.length} 细分`) : null),
        el('div', {class: 'service-meta-line'},
          item.entry ? el('span', {class: 'mono'}, item.entry) : null,
          el('span', {}, `${item.rules.length} 条规则`),
          roleSummary ? el('span', {}, roleSummary) : null,
          el('span', {}, `更新 ${item.updated}`)),
        hit ? el('div', {class: 'service-hit'},
          el('span', {class: 'badge fmt-ds'}, '命中'),
          el('code', {}, hit[0]),
          el('span', {class: 'section-meta'}, hit[1])) : null),
      el('div', {class: 'service-actions'},
        el('button', {
          type: 'button',
          class: 'btn primary sm',
          title: `复制 ${pref.kind} 引用`,
          onclick: e => { e.stopPropagation(); copy(pref.line, `${item.name} (${pref.kind})`); },
        }, `复制 ${pref.kind === 'DOMAIN-SET' ? 'DOMAIN-SET' : 'RULE-SET'}`),
        el('button', {
          type: 'button',
          class: 'btn subtle sm',
          onclick: e => { e.stopPropagation(); openDrawer(item.id, hit ? hit[0] : null, e.currentTarget); },
        }, '详情')));
  }

  // ---------------------------------------------------------------- 全库浏览
  function renderSceneFilterChips() {
    const activeScenes = A.scenes.filter(s => s.ruleset);
    const noSceneCount = A.services.filter(s => !s.scene).length;
    const options = [
      {key: 'all', label: '全部', count: allItems.length},
      ...activeScenes.map(sc => ({key: sc.name, label: sc.name, count: sc.services})),
      {key: '__system__', label: '系统与网络', count: noSceneCount},
      {key: '__shared__', label: '共享源', count: A.shared.length},
    ];
    $('#sceneFilter').replaceChildren(...options.map(opt => el('button', {
      type: 'button',
      role: 'tab',
      class: 'chip-btn',
      'aria-selected': String(state.scene === opt.key),
      onclick: () => {
        state.scene = opt.key;
        state.browseLimit = PAGE_SIZE;
        writeUrl(false);
        renderSceneFilterChips();
        renderBrowseList();
      },
    }, opt.label, el('span', {class: 'chip-n'}, opt.count))));
  }

  function filteredBrowseItems() {
    let list = allItems;
    if (state.scene === '__shared__') list = A.shared;
    else if (state.scene === '__system__') list = A.services.filter(s => !s.scene);
    else if (state.scene !== 'all') list = A.services.filter(s => s.scene === state.scene);

    if (state.facet === 'ip') list = list.filter(isIpItem);
    else if (state.facet === 'subset') list = list.filter(s => s.subsets?.length);
    else if (state.facet === 'shared') list = list.filter(s => s.id.startsWith('@'));

    const copyList = [...list];
    if (state.sort === 'popular') {
      copyList.sort((a, b) => b.rules.length - a.rules.length || a.name.localeCompare(b.name, 'zh'));
    } else if (state.sort === 'updated') {
      copyList.sort((a, b) => b.updated.localeCompare(a.updated) || b.rules.length - a.rules.length);
    } else {
      copyList.sort((a, b) => a.name.localeCompare(b.name, 'zh'));
    }
    return copyList;
  }

  function renderBrowseList() {
    const items = filteredBrowseItems();
    const total = items.length;
    const shown = items.slice(0, state.browseLimit);
    $('#browseInfo').textContent = `当前筛选 ${total.toLocaleString()} 项${total > shown.length ? `，已显示 ${shown.length} 项` : ''}`;
    const box = $('#browseList');
    if (!shown.length) {
      box.replaceChildren(el('div', {class: 'empty-state'}, '当前筛选条件下没有匹配的服务。'));
    } else {
      box.replaceChildren(...shown.map(item => renderServiceRow(item, null)));
    }
    const remaining = total - shown.length;
    $('#browseMoreWrap').hidden = remaining <= 0;
    if (remaining > 0) {
      $('#browseMoreBtn').textContent = `加载更多（剩余 ${remaining.toLocaleString()} 项）`;
    }
  }

  // ---------------------------------------------------------------- 全局搜索
  function normalizeTarget(q) {
    let t = q.trim();
    if (!t) return '';
    if (t.includes('://')) { try { t = new URL(t).hostname; } catch { t = t.replace(/^[a-z]+:\/\//i, '').split(/[/?#]/)[0]; } }
    else if (t.startsWith('[') && t.includes(']')) t = t.slice(1, t.indexOf(']'));
    else {
      t = t.split(/[/?#]/)[0];
      if ((t.match(/:/g) || []).length === 1) t = t.replace(/:\d+$/, '');
    }
    return t.replace(/^\.+|\.+$/g, '').toLowerCase();
  }

  function domainOwner(q) {
    const h = normalizeTarget(q);
    if (!h) return null;
    const isHost = /^[a-z0-9.-]+\.[a-z]{2,}$/.test(h);
    const isV4 = /^(\d{1,3}\.){3}\d{1,3}$/.test(h) && h.split('.').every(n => +n < 256);
    const isV6 = h.includes(':') && /^[0-9a-f:.]+$/i.test(h);
    if (!isHost && !isV4 && !isV6) return null;
    const sid = FlowFeedback.match(lib, h);
    if (!sid) return {host: h, isIp: isV4 || isV6};
    const s = byId.get(sid);
    const rule = s.rules.find(([r]) => {
      const [k, v] = r.split(',');
      if (k === 'DOMAIN') return v === h;
      if (k === 'DOMAIN-SUFFIX') return h === v || h.endsWith('.' + v);
      if (k === 'IP-CIDR' || k === 'IP-CIDR6') return FlowFeedback.match(FlowFeedback.library([{id: 'x', name: 'x', rules: [[r, '']]}], []), h) === 'x';
      return false;
    });
    return {host: h, isIp: isV4 || isV6, s, rule};
  }

  function renderSearch() {
    const rawQ = state.q.trim();
    const q = rawQ.toLowerCase();
    $('#clearSearch').hidden = !rawQ;
    if (!q) {
      $('#homePane').hidden = false;
      $('#searchPane').hidden = true;
      return;
    }
    $('#homePane').hidden = true;
    $('#searchPane').hidden = false;

    // 1. 域名/IP 归属直达横幅
    const owner = domainOwner(rawQ);
    const banner = $('#ownerBanner');
    if (owner?.s) {
      const s = owner.s;
      const region = s.id.startsWith('@') ? 'global' : s.region;
      const pref = primaryRef(s, region);
      banner.className = 'owner-banner';
      banner.hidden = false;
      banner.replaceChildren(
        el('div', {class: 'owner-banner-text'},
          el('div', {class: 'owner-banner-title'},
            el('code', {}, owner.host), ' 归属于 ', el('strong', {}, s.name),
            s.scene ? `（${s.scene}）` : (s.id.startsWith('@') ? '（共享源）' : '（系统与网络）')),
          owner.rule ? el('div', {class: 'owner-banner-sub'}, '命中规则：', el('code', {}, owner.rule[0]), ` · 作用：${owner.rule[1]}`) : null),
        el('div', {class: 'owner-banner-actions'},
          el('button', {
            type: 'button',
            class: 'btn primary sm',
            onclick: () => copy(pref.line, `${s.name} (${pref.kind})`),
          }, `复制 ${pref.kind}`),
          el('button', {
            type: 'button',
            class: 'btn sm',
            onclick: e => openDrawer(s.id, owner.rule ? owner.rule[0] : null, e.currentTarget),
          }, '查看详情')));
    } else if (owner && !owner.s) {
      banner.className = 'owner-banner miss';
      banner.hidden = false;
      banner.replaceChildren(
        el('div', {class: 'owner-banner-text'},
          el('div', {class: 'owner-banner-title'}, el('code', {}, owner.host), ' 未被 FlowAtlas 任何规则命中（会走 FINAL）'),
          el('div', {class: 'owner-banner-sub'}, '可将此主机带入本地「日志反馈」按分类标准查看归属建议。')),
        el('div', {class: 'owner-banner-actions'},
          el('button', {
            type: 'button',
            class: 'btn primary sm',
            onclick: () => {
              $('#traceInput').value = owner.host;
              switchTab('feedback', true);
              analyse();
            },
          }, '带入日志反馈分析 →')));
    } else {
      banner.hidden = true;
    }

    // 2. 场景匹配
    const matchedScenes = A.scenes.filter(sc => sc.ruleset && (sc.name.toLowerCase().includes(q) || sc.slug.toLowerCase().includes(q)));
    $('#sceneMatchesWrap').hidden = !matchedScenes.length;
    if (matchedScenes.length) {
      $('#sceneMatchesCount').textContent = `${matchedScenes.length} 个场景`;
      $('#sceneMatches').replaceChildren(...matchedScenes.map(sc => {
        const region = sc.name === '国内直连' ? 'cn' : 'global';
        const pref = primaryRef(sc, region);
        return el('article', {class: 'scene-card'},
          el('div', {class: 'scene-card-top'},
            el('div', {class: 'scene-card-title'}, el('span', {class: 'order-num'}, sc.order - 1), el('h3', {}, sc.name)),
            el('span', {class: 'scene-count'}, `${sc.services} 项 · ${sc.rules} 条`)),
          el('div', {class: 'scene-badges'}, ...formatBadges(sc, false)),
          el('div', {class: 'scene-card-sub'},
            el('button', {type: 'button', class: 'btn primary sm', onclick: () => copy(pref.line, `${sc.name} ${pref.kind}`)}, `复制 ${pref.kind}`),
            el('button', {type: 'button', class: 'btn subtle sm', onclick: e => openDrawer(`scene:${sc.slug}`, null, e.currentTarget)}, '查看成员')));
      }));
    }

    // 3. 地区匹配
    const matchedRegions = A.regions.filter(r => r.name.toLowerCase().includes(q) || r.cc.toLowerCase() === q || (`${r.cc} ip`).includes(q));
    $('#regionMatchesWrap').hidden = !matchedRegions.length;
    if (matchedRegions.length) {
      $('#regionMatchesCount').textContent = `${matchedRegions.length} 个地区`;
      $('#regionMatches').replaceChildren(...matchedRegions.map(r => {
        const merged = r.files[0];
        const reg = r.cc === 'CN' ? 'cn' : 'global';
        return el('article', {class: 'scene-card'},
          el('div', {class: 'scene-card-top'},
            el('div', {class: 'scene-card-title'}, el('h3', {}, `${r.name} (${r.cc})`), el('span', {class: 'badge fmt-ip'}, 'APNIC IP')),
            el('span', {class: 'scene-count'}, `${merged.prefixes.toLocaleString()} 段`)),
          el('div', {class: 'scene-card-sub'},
            el('button', {
              type: 'button',
              class: 'btn primary sm',
              onclick: () => copy(refLine('RULE-SET', merged.path, policy(reg), ',no-resolve'), `${r.name} 合并 IP`),
            }, '复制合并版'),
            el('button', {type: 'button', class: 'btn subtle sm', onclick: () => switchTab('regions', true)}, '全部地区 IP')));
      }));
    }

    // 4. 服务与共享源匹配
    const out = [];
    if (owner?.s) out.push([owner.s, owner.rule, 0]);
    for (const s of allItems) {
      if (owner?.s === s) continue;
      const name = s.name.toLowerCase();
      const id = s.id.toLowerCase();
      const entry = (s.entry || '').toLowerCase();
      const scene = (s.scene || '').toLowerCase();
      let score = 0;
      let hit = null;
      if (name === q || id === q || id.endsWith('/' + q)) score = 1;
      else if (name.startsWith(q) || id.split('/').pop().startsWith(q)) score = 2;
      else if (name.includes(q) || id.includes(q) || entry.includes(q)) score = 3;
      else {
        hit = s.rules.find(([r]) => (r.split(',')[1] || '').toLowerCase().includes(q));
        if (hit) score = 4;
        else if (scene.includes(q)) score = 5;
        else {
          hit = s.rules.find(([, role]) => role.toLowerCase().includes(q));
          if (hit) score = 6;
        }
      }
      if (score) out.push([s, hit, score]);
    }
    out.sort((a, b) => a[2] - b[2] || b[0].rules.length - a[0].rules.length || a[0].name.localeCompare(b[0].name, 'zh'));

    const shown = out.slice(0, state.searchLimit);
    $('#resultInfo').textContent = out.length
      ? `找到 ${out.length.toLocaleString()} 项${out.length > shown.length ? `，当前显示 ${shown.length} 项` : ''}`
      : '无匹配主库或共享源';

    const box = $('#searchResults');
    if (!shown.length) {
      box.replaceChildren(el('div', {class: 'empty-state'}, `未找到与「${rawQ}」匹配的主库或共享源；可以尝试输入完整域名或简称。`));
    } else {
      box.replaceChildren(...shown.map(([s, hit]) => renderServiceRow(s, hit)));
    }
    const rem = out.length - shown.length;
    $('#searchMoreWrap').hidden = rem <= 0;
    if (rem > 0) $('#searchMoreBtn').textContent = `加载更多结果（剩余 ${rem.toLocaleString()} 项）`;
  }

  // ---------------------------------------------------------------- 详情抽屉
  function renderDrawerContent() {
    if (!drawerTarget) return;
    const isScene = drawerTarget.type === 'scene';
    const badgesEl = $('#drawerBadges');
    const actionsEl = $('#drawerActions');
    const bodyEl = $('#drawerBody');
    badgesEl.replaceChildren();
    actionsEl.replaceChildren();
    bodyEl.replaceChildren();

    if (isScene) {
      const sc = drawerTarget.item;
      const region = sc.name === '国内直连' ? 'cn' : 'global';
      const members = sceneMembers.get(sc.name) || [];
      const activeIdx = A.scenes.filter(s => s.ruleset).indexOf(sc) + 1;
      badgesEl.append(
        el('span', {class: 'badge scene-tag'}, `推荐顺序 #${activeIdx}`),
        ...formatBadges(sc, false));
      $('#drawerTitle').textContent = `${sc.name} · 场景聚合`;
      $('#drawerSub').textContent = `${sc.services} 份主库 · ${sc.rules} 条规则${sc.shared?.length ? ` · 含 ${sc.shared.length} 份专属共享源` : ''}`;

      actionsEl.append(
        ...copyButtons(sc, region, '', true),
        el('button', {
          type: 'button',
          class: 'btn subtle sm',
          onclick: () => {
            const p = sc.domainset ? rawRefLine('DOMAIN-SET', sc.domainset, policy(region)) : rawRefLine('RULE-SET', sc.ruleset, policy(region));
            copy(p, 'GitHub Raw 备选引用');
          },
        }, 'Raw 备选'),
        el('a', {class: 'btn subtle sm', href: blobUrl(sc.domainset || sc.ruleset), target: '_blank', rel: 'noopener'}, '查看源文件'),
        el('button', {
          type: 'button',
          class: 'btn ghost sm',
          onclick: () => copy(location.href, '直达链接'),
        }, '分享链接'));

      // 配置示例
      const exLines = [];
      if (sc.domainset) exLines.push(`# 推荐：纯域名 DOMAIN-SET（更省内存）\n${refLine('DOMAIN-SET', sc.domainset, policy(region))}`);
      exLines.push(`# ${sc.domainset ? '备选：RULE-SET' : '含官方 IP，仅支持 RULE-SET'}\n${refLine('RULE-SET', sc.ruleset, policy(region))}`);
      bodyEl.append(
        el('div', {class: 'drawer-block'},
          el('h3', {}, 'Surge [Rule] 配置示例'),
          el('div', {class: 'code-panel'}, el('pre', {class: 'code-pre'}, exLines.join('\n\n')))),
        el('div', {class: 'drawer-block'},
          el('h3', {}, `包含的主库服务（${members.length} 份）`),
          (() => {
            const filterInput = el('input', {type: 'search', class: 'drawer-filter-input', placeholder: '筛选本场景内的服务…'});
            const jumpBtn = el('button', {
              type: 'button',
              class: 'btn subtle sm',
              onclick: () => {
                state.scene = sc.name;
                state.q = '';
                $('#q').value = '';
                closeDrawer(false);
                switchTab('browse', true);
                renderSceneFilterChips();
                renderBrowseList();
              },
            }, '在列表页浏览全部');
            const listBox = el('div', {class: 'rule-table-box'});
            const renderMembers = () => {
              const kw = filterInput.value.trim().toLowerCase();
              const filtered = kw ? members.filter(m => m.name.toLowerCase().includes(kw) || m.id.toLowerCase().includes(kw)) : members;
              listBox.replaceChildren(...filtered.slice(0, 120).map(m => el('div', {class: 'rule-item'},
                el('div', {class: 'rule-item-main'},
                  el('div', {class: 'rule-line'}, `${m.name} (${m.id})`),
                  el('div', {class: 'rule-role'}, `${m.rules.length} 条规则${m.entry ? ` · ${m.entry}` : ''}`)),
                el('button', {type: 'button', class: 'btn subtle sm', onclick: () => openDrawer(m.id, null, drawerTrigger)}, '打开'))));
              if (filtered.length > 120) {
                listBox.append(el('div', {class: 'empty-state'}, `仅展示前 120 项，共 ${filtered.length} 项；可输入关键词缩小范围。`));
              } else if (!filtered.length) {
                listBox.append(el('div', {class: 'empty-state'}, '没有匹配的服务。'));
              }
            };
            filterInput.addEventListener('input', renderMembers);
            renderMembers();
            return el('div', {},
              el('div', {class: 'drawer-filter-bar'}, filterInput, jumpBtn),
              listBox);
          })()));
      return;
    }

    // 主库或共享源
    const item = drawerTarget.item;
    const isShared = item.id.startsWith('@');
    const region = isShared ? 'global' : item.region;
    const sourceJsonRel = isShared ? `sources/shared/${item.id.slice(1)}.json` : `sources/services/${item.id}.json`;

    badgesEl.append(...formatBadges(item, true));
    $('#drawerTitle').textContent = item.name;
    $('#drawerSub').textContent = `${item.id} · ${item.rules.length} 条规则 · 更新于 ${item.updated}`;

    actionsEl.append(
      ...copyButtons(item, region, '', true),
      el('button', {
        type: 'button',
        class: 'btn subtle sm',
        onclick: () => {
          const line = item.domainset ? rawRefLine('DOMAIN-SET', item.domainset, policy(region)) : rawRefLine('RULE-SET', item.ruleset, policy(region));
          copy(line, 'GitHub Raw 备选引用');
        },
      }, 'Raw 备选'),
      el('a', {class: 'btn subtle sm', href: blobUrl(sourceJsonRel), target: '_blank', rel: 'noopener'}, '源码与依据'),
      el('button', {
        type: 'button',
        class: 'btn ghost sm',
        onclick: () => copy(location.href, '直达链接'),
      }, '分享链接'));

    // 1. 概览与作用分布
    const overview = el('div', {class: 'drawer-block'}, el('h3', {}, '服务概览'));
    if (item.roles) {
      overview.append(el('div', {class: 'role-pills'},
        ...ROLE_ORDER.filter(r => item.roles[r]).map(r => el('span', {class: 'role-pill'}, `${r} · ${item.roles[r]}`))));
    }
    const metaList = el('ul', {class: 'drawer-meta-list'});
    if (!isShared) {
      metaList.append(el('li', {}, item.entry ? ['主入口：', el('code', {}, item.entry)] : '系统级服务（无独立网页入口）'));
      metaList.append(el('li', {}, `所属场景：${item.scene || '不进场景（需按需单独引用）'}`));
    }
    if (item.coverage?.length) {
      metaList.append(el('li', {}, '上游覆盖对照：' + item.coverage.map(c => `${c.upstream}:${c.list} ${c.covered}%`).join(' · ')));
    }
    if (item.notes?.length) {
      for (const n of item.notes) metaList.append(el('li', {}, `标注：${n}`));
    }
    if (metaList.childElementCount) overview.append(metaList);
    bodyEl.append(overview);

    // 关联共享源 / 共用者
    if (item.shared?.length) {
      bodyEl.append(el('div', {class: 'drawer-block'},
        el('h3', {}, '依赖的共享源（跨场景共享源需单独引用）'),
        el('div', {class: 'member-chips'}, ...item.shared.map(ref => el('button', {
          type: 'button',
          class: 'member-chip mono',
          onclick: () => openDrawer(ref, null, drawerTrigger),
        }, ref)))));
    }
    if (isShared && item.users?.length) {
      bodyEl.append(el('div', {class: 'drawer-block'},
        el('h3', {}, `共用此共享源的服务（${item.users.length} 个）`),
        el('div', {class: 'member-chips'}, ...item.users.map(uid => {
          const u = byId.get(uid);
          return el('button', {
            type: 'button',
            class: 'member-chip',
            onclick: () => openDrawer(uid, null, drawerTrigger),
          }, u ? `${u.name}` : uid);
        }))));
    }

    // 细分模块
    if (item.subsets?.length) {
      bodyEl.append(el('div', {class: 'drawer-block'},
        el('h3', {}, '可选细分模块（需排在主库之前）'),
        ...item.subsets.map(sub => el('div', {class: 'drawer-subset-row'},
          el('div', {}, el('strong', {}, sub.name), el('span', {class: 'section-meta'}, ` · ${sub.count} 条规则`)),
          el('div', {class: 'drop-actions'}, ...copyButtons(sub, region, '', true))))));
    }

    // 2. 配置示例
    const exLines = [];
    if (item.domainset) exLines.push(`# 推荐：纯域名 DOMAIN-SET（更省内存）\n${refLine('DOMAIN-SET', item.domainset, policy(region))}`);
    exLines.push(`# ${item.domainset ? '备选：RULE-SET' : '含官方服务 IP，仅支持 RULE-SET'}\n${refLine('RULE-SET', item.ruleset, policy(region))}`);
    bodyEl.append(el('div', {class: 'drawer-block'},
      el('h3', {}, 'Surge [Rule] 配置示例'),
      el('div', {class: 'code-panel'}, el('pre', {class: 'code-pre'}, exLines.join('\n\n')))));

    // 3. 规则明细（带筛选与条数感知复制）
    const filterInput = el('input', {type: 'search', class: 'drawer-filter-input', placeholder: `筛选 ${item.rules.length} 条规则（域名或作用）…`});
    const copyRulesBtn = el('button', {type: 'button', class: 'btn subtle sm'});
    const listBox = el('div', {class: 'rule-table-box'});
    let filteredRules = item.rules;

    const renderRules = () => {
      const kw = filterInput.value.trim().toLowerCase();
      filteredRules = kw
        ? item.rules.filter(([r, role]) => r.toLowerCase().includes(kw) || role.toLowerCase().includes(kw))
        : item.rules;
      copyRulesBtn.textContent = kw
        ? `复制筛选出的 ${filteredRules.length} 条（共 ${item.rules.length} 条）`
        : `复制全部 ${item.rules.length} 条规则`;
      copyRulesBtn.disabled = !filteredRules.length;

      if (!filteredRules.length) {
        listBox.replaceChildren(el('div', {class: 'empty-state'}, '没有匹配的规则行。'));
        return;
      }
      let hlNode = null;
      const rows = filteredRules.map(([r, role]) => {
        const isHl = drawerTarget.highlight && drawerTarget.highlight === r;
        const row = el('div', {class: `rule-item${isHl ? ' highlight' : ''}`},
          el('div', {class: 'rule-item-main'},
            el('div', {class: 'rule-line'}, r),
            el('div', {class: 'rule-role'}, role)),
          el('button', {
            type: 'button',
            class: 'btn ghost sm',
            onclick: () => copy(r, '单条规则'),
          }, '复制'));
        if (isHl) hlNode = row;
        return row;
      });
      listBox.replaceChildren(...rows);
      if (hlNode && !kw) requestAnimationFrame(() => hlNode.scrollIntoView({block: 'center'}));
    };

    copyRulesBtn.addEventListener('click', () => {
      const text = filteredRules.map(([r]) => r).join('\n');
      const kw = filterInput.value.trim();
      copy(text, kw ? `已筛选的 ${filteredRules.length} 条规则` : `全部 ${filteredRules.length} 条规则`);
    });
    filterInput.addEventListener('input', renderRules);
    renderRules();

    bodyEl.append(el('div', {class: 'drawer-block'},
      el('h3', {}, `规则明细（${item.rules.length} 条）`),
      el('div', {class: 'drawer-filter-bar'}, filterInput, copyRulesBtn),
      listBox));
  }

  function openDrawer(id, highlightRule = null, triggerEl = null) {
    let target = null;
    if (id.startsWith('scene:')) {
      const sc = sceneBySlug.get(id.slice(6));
      if (sc && sc.ruleset) target = {type: 'scene', id, item: sc, highlight: null};
    } else if (byId.has(id)) {
      target = {type: 'service', id, item: byId.get(id), highlight: highlightRule};
    }
    if (!target) return;
    drawerTarget = target;
    drawerTrigger = triggerEl || document.activeElement;
    state.open = id;
    writeUrl(false);
    renderDrawerContent();
    $('#drawerBackdrop').hidden = false;
    $('#drawer').hidden = false;
    document.body.classList.add('drawer-open');
    $('#drawerClose').focus();
  }

  function closeDrawer(updateUrl = true) {
    if (!drawerTarget) return;
    drawerTarget = null;
    state.open = '';
    $('#drawerBackdrop').hidden = true;
    $('#drawer').hidden = true;
    document.body.classList.remove('drawer-open');
    if (updateUrl) writeUrl(false);
    if (drawerTrigger && typeof drawerTrigger.focus === 'function') {
      try { drawerTrigger.focus(); } catch {}
    }
    drawerTrigger = null;
  }

  // ---------------------------------------------------------------- 新手推荐 / 场景 / 地区
  function renderStarter() {
    const P = $('#policyProxy').value.trim() || 'Proxy';
    const D = $('#policyDirect').value.trim() || 'DIRECT';
    const lines = ['# FlowAtlas 新手推荐组合（按推荐顺序粘贴至 Surge [Rule]）'];
    let count = 0;
    for (const sc of A.scenes) {
      if (!sc.ruleset) continue;
      const pol = sc.name === '国内直连' ? D : P;
      lines.push(`# ${sc.name}（${sc.services} 份主库 · ${sc.rules} 条规则）`);
      lines.push(sc.domainset ? refLine('DOMAIN-SET', sc.domainset, pol) : refLine('RULE-SET', sc.ruleset, pol));
      count++;
    }
    lines.push('# 地区 IP：放在 [Rule] 末尾、FINAL 之前，带 no-resolve');
    lines.push(refLine('RULE-SET', 'Regions/APNIC/CN.list', D, ',no-resolve'));
    lines.push(`FINAL,${P},dns-failed`);
    $('#starterCode').textContent = lines.join('\n');
    $('#starterMeta').textContent = `${count} 个场景 + CN 地区 IP + FINAL · 策略：${P} / ${D}`;

    const skipped = A.scenes.filter(s => !s.ruleset && s.name !== '地区 IP');
    $('#starterNotes').replaceChildren(
      el('div', {class: 'callout-item'}, el('strong', {}, '不含广告拦截'), skipped.map(s => s.note).join('；') || '广告拦截暂不提供。'),
      el('div', {class: 'callout-item'}, el('strong', {}, '系统与网络类按需单引'), 'DNS、NTP、测速、VPN 共 27 份主库不进任何场景，需要时在「规则库」筛选「系统与网络」单独复制，排在场景聚合前面。'),
      el('div', {class: 'callout-item'}, el('strong', {}, '跨场景共享源'), '多个场景共用的基础资源域（如 Google、Apple 共用域）不在场景聚合内，需要时单独复制引用并排在场景前。'));
  }

  function renderScenesFull() {
    $('#sceneList').replaceChildren(...A.scenes.map(sc => {
      if (!sc.ruleset) {
        return el('article', {class: 'scene-full-row muted-row'},
          el('div', {class: 'scene-full-info'},
            el('div', {class: 'scene-full-head'},
              el('span', {class: 'order-num'}, sc.order),
              el('h3', {}, sc.name),
              el('span', {class: 'badge scene-tag'}, sc.name === '地区 IP' ? '独立分类' : '暂不提供')),
            el('p', {class: 'scene-full-desc'}, sc.note)),
          sc.name === '地区 IP'
            ? el('div', {class: 'scene-full-actions'}, el('button', {type: 'button', class: 'btn subtle sm', onclick: () => switchTab('regions', true)}, '前往地区 IP →'))
            : null);
      }
      const region = sc.name === '国内直连' ? 'cn' : 'global';
      const members = sceneMembers.get(sc.name) || [];
      const preview = members.slice(0, 8).map(m => m.name).join('、') + (members.length > 8 ? ` 等 ${members.length} 份` : '');
      return el('article', {class: 'scene-full-row'},
        el('div', {class: 'scene-full-info'},
          el('div', {class: 'scene-full-head'},
            el('span', {class: 'order-num'}, sc.order),
            el('h3', {}, sc.name),
            ...formatBadges(sc, false),
            el('span', {class: 'section-meta'}, `${sc.services} 份主库 · ${sc.rules} 条规则`)),
          el('p', {class: 'scene-full-desc'}, preview)),
        el('div', {class: 'scene-full-actions'},
          ...copyButtons(sc, region, '', true),
          el('button', {
            type: 'button',
            class: 'btn subtle sm',
            onclick: e => openDrawer(`scene:${sc.slug}`, null, e.currentTarget),
          }, '详情与成员')));
    }));
  }

  function renderRegions() {
    $('#regionsDesc').replaceChildren(
      '数据来自 APNIC 官方分配报告（快照 ', el('code', {}, A.meta.apnic),
      '），独立于域名规则。引用时必须加 ', el('code', {}, 'no-resolve'),
      ' 并放在 ', el('code', {}, '[Rule]'), ' 末尾、', el('code', {}, 'FINAL'),
      ' 之前；登记地区仅表示分配归属，不代表服务器实际位置。');
    const labels = ['合并版 (v4+v6)', '仅 IPv4', '仅 IPv6'];
    $('#regionList').replaceChildren(...A.regions.map(r => {
      const reg = r.cc === 'CN' ? 'cn' : 'global';
      return el('article', {class: 'region-card'},
        el('div', {class: 'region-card-head'},
          el('h3', {}, `${r.name}`),
          el('span', {class: `badge ${r.cc === 'CN' ? 'scene-cn' : 'scene-tag'} mono`}, r.cc)),
        el('div', {class: 'region-files'}, ...r.files.map((f, idx) => el('div', {class: 'region-file-row'},
          el('div', {class: 'region-file-meta'},
            el('span', {class: 'region-file-name'}, labels[idx] || f.path.split('/').pop()),
            el('code', {class: 'service-id mono'}, f.path.split('/').pop()),
            el('span', {class: 'region-file-count'}, `${f.prefixes.toLocaleString()} 段`)),
          el('button', {
            type: 'button',
            class: `btn ${idx === 0 ? 'primary' : 'subtle'} sm`,
            onclick: () => copy(refLine('RULE-SET', f.path, policy(reg), ',no-resolve'), `${r.name} ${labels[idx] || ''}`),
          }, '复制 RULE-SET')))));
    }));
  }

  // ---------------------------------------------------------------- 日志反馈
  function renderFeedbackRows() {
    if (!lastResult) return;
    const rows = feedbackKind === 'all' ? lastResult.rows : lastResult.rows.filter(r => r.kind === feedbackKind);
    const tb = $('#feedbackTable tbody');
    tb.replaceChildren(...rows.slice(0, 500).map(r => {
      const ownerCell = r.owner
        ? el('td', {}, ...r.owner.split(' / ').flatMap((part, i) => [
            i > 0 ? ' / ' : null,
            byId.has(part)
              ? el('a', {href: `#browse?open=${encodeURIComponent(part)}`, onclick: e => { e.preventDefault(); openDrawer(part, null, e.currentTarget); }}, part)
              : part,
          ]))
        : el('td', {}, '—');
      return el('tr', {},
        el('td', {}, r.count),
        el('td', {class: 'mono'}, r.host),
        el('td', {}, el('span', {class: `badge ${r.kind === '新服务' ? 'scene-cn' : 'scene-tag'}`}, r.kind)),
        ownerCell,
        el('td', {}, r.note + (r.matched ? `（本库已由 ${r.matched} 命中，请检查规则顺序或是否已订阅）` : '')));
    }));
    $('#feedbackTableWrap').hidden = !rows.length;
  }

  function analyse() {
    let records;
    try { records = FlowFeedback.parse($('#traceInput').value); }
    catch {
      $('#feedbackSummary').hidden = false;
      $('#feedbackInfo').textContent = '无法解析这段记录，请检查是否为合法 JSON / JSONL / CSV 或主机列表。';
      $('#feedbackKindFilter').replaceChildren();
      $('#feedbackTableWrap').hidden = true;
      $('#copyMissing').disabled = true;
      return;
    }
    if (!records.length) {
      $('#feedbackSummary').hidden = false;
      $('#feedbackInfo').textContent = '未检测到可分析的请求记录，请先粘贴内容或选择日志文件。';
      $('#feedbackKindFilter').replaceChildren();
      $('#feedbackTableWrap').hidden = true;
      $('#copyMissing').disabled = true;
      return;
    }
    lastResult = FlowFeedback.analyse(records, lib);
    feedbackKind = 'all';
    const rows = lastResult.rows;
    const hits = rows.reduce((a, r) => a + r.count, 0);
    $('#feedbackSummary').hidden = false;
    $('#feedbackInfo').textContent = `共解析 ${records.length.toLocaleString()} 条请求；${lastResult.finalKnown ? '走 FINAL 的' : '未被命中的'}主机 ${rows.length} 个（合计 ${hits.toLocaleString()} 次）。`;

    const kindCounts = new Map();
    for (const r of rows) kindCounts.set(r.kind, (kindCounts.get(r.kind) || 0) + 1);
    const filters = [['all', '全部', rows.length], ...[...kindCounts.entries()].map(([k, n]) => [k, k, n])];
    $('#feedbackKindFilter').replaceChildren(...filters.map(([key, label, n]) => el('button', {
      type: 'button',
      class: `seg${feedbackKind === key ? ' active' : ''}`,
      onclick: e => {
        feedbackKind = key;
        $('#feedbackKindFilter').querySelectorAll('.seg').forEach(b => b.classList.remove('active'));
        e.currentTarget.classList.add('active');
        renderFeedbackRows();
      },
    }, `${label} ${n}`)));

    $('#copyMissing').disabled = !rows.length;
    renderFeedbackRows();
  }

  // ---------------------------------------------------------------- 视图切换
  function switchTab(tab, push = false) {
    state.tab = TABS.includes(tab) ? tab : 'browse';
    document.querySelectorAll('.tab').forEach(t => { t.hidden = t.id !== 'tab-' + state.tab; });
    document.querySelectorAll('.tabs a').forEach(a => a.setAttribute('aria-current', a.dataset.tab === state.tab ? 'page' : 'false'));
    writeUrl(push);
  }

  function syncFromHash() {
    const parsed = readUrl();
    state.tab = parsed.tab;
    state.q = parsed.q;
    state.scene = parsed.scene;
    $('#q').value = state.q;
    document.querySelectorAll('.tab').forEach(t => { t.hidden = t.id !== 'tab-' + state.tab; });
    document.querySelectorAll('.tabs a').forEach(a => a.setAttribute('aria-current', a.dataset.tab === state.tab ? 'page' : 'false'));
    renderSceneFilterChips();
    renderBrowseList();
    renderSearch();
    if (parsed.open && parsed.open !== state.open) openDrawer(parsed.open, null, null);
    else if (!parsed.open && drawerTarget) closeDrawer(false);
  }

  // ---------------------------------------------------------------- 初始化
  async function init() {
    applyTheme(document.documentElement.dataset.theme || null, false);
    darkMQ.addEventListener('change', () => {
      if (!document.documentElement.dataset.theme) applyTheme(null, false);
    });
    $('#themeToggle').addEventListener('click', () => {
      applyTheme(currentTheme() === 'dark' ? 'light' : 'dark', true);
    });

    try {
      const savedP = localStorage.getItem('flowatlas-policy-proxy');
      const savedD = localStorage.getItem('flowatlas-policy-direct');
      if (savedP) $('#policyProxy').value = savedP;
      if (savedD) $('#policyDirect').value = savedD;
    } catch {}

    const res = await fetch(script.dataset.src);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    A = await res.json();

    allItems = [...A.services, ...A.shared];
    byId = new Map(allItems.map(s => [s.id, s]));
    sceneBySlug = new Map(A.scenes.map(sc => [sc.slug, sc]));
    sceneMembers = new Map();
    for (const s of A.services) {
      if (!s.scene) continue;
      if (!sceneMembers.has(s.scene)) sceneMembers.set(s.scene, []);
      sceneMembers.get(s.scene).push(s);
    }
    for (const list of sceneMembers.values()) {
      list.sort((a, b) => b.rules.length - a.rules.length || a.name.localeCompare(b.name, 'zh'));
    }
    lib = FlowFeedback.library(A.services, A.shared);

    const m = A.meta;
    const rev = m.commit ? m.commit.slice(0, 10) : '';
    $('#release').textContent = `${m.version}${rev ? ' · ' + rev : ''} · ${m.date}`;
    $('#statScenes').textContent = String(A.scenes.filter(s => s.ruleset).length);
    $('#statServices').textContent = m.counts.services.toLocaleString();
    $('#statShared').textContent = m.counts.shared.toLocaleString();
    $('#statRules').textContent = m.counts.rules.toLocaleString();
    $('#statRegions').textContent = String(A.regions.length);
    $('#legacyNote').textContent = `v3.0.0 及以前发布的 ${m.counts.legacy} 个旧地址（Surge/、Specific/、Bundles/、Regions/）全部保留，命中内容与旧版一致，可继续订阅；新配置建议使用本页复制的新地址。`;

    renderQuickScenes();
    renderStarter();
    renderScenesFull();
    renderRegions();

    // 导航与快捷跳转
    document.querySelectorAll('.tabs a, [data-jump]').forEach(link => {
      link.addEventListener('click', e => {
        const target = link.dataset.tab || link.dataset.jump;
        if (!target) return;
        e.preventDefault();
        switchTab(target, true);
      });
    });
    $('#brandHome').addEventListener('click', e => {
      e.preventDefault();
      state.q = '';
      state.scene = 'all';
      $('#q').value = '';
      closeDrawer(false);
      switchTab('browse', true);
      renderSceneFilterChips();
      renderBrowseList();
      renderSearch();
    });

    // 搜索框（带防抖）
    $('#q').addEventListener('input', () => {
      clearTimeout(searchTimer);
      searchTimer = setTimeout(() => {
        state.q = $('#q').value;
        state.searchLimit = 50;
        if (state.q.trim() && state.tab !== 'browse') switchTab('browse', false);
        writeUrl(false);
        renderSearch();
      }, 90);
    });
    $('#clearSearch').addEventListener('click', () => {
      state.q = '';
      $('#q').value = '';
      writeUrl(false);
      renderSearch();
      $('#q').focus();
    });

    // 策略名同步与持久化
    const onPolicyChange = () => {
      try {
        localStorage.setItem('flowatlas-policy-proxy', $('#policyProxy').value);
        localStorage.setItem('flowatlas-policy-direct', $('#policyDirect').value);
      } catch {}
      renderStarter();
      if (drawerTarget) renderDrawerContent();
    };
    $('#policyProxy').addEventListener('input', onPolicyChange);
    $('#policyDirect').addEventListener('input', onPolicyChange);

    // 筛选、排序与分页
    $('#facetGroup').addEventListener('click', e => {
      const btn = e.target.closest('[data-facet]');
      if (!btn) return;
      state.facet = btn.dataset.facet;
      state.browseLimit = PAGE_SIZE;
      $('#facetGroup').querySelectorAll('.seg').forEach(b => b.classList.toggle('active', b === btn));
      renderBrowseList();
    });
    $('#sortSelect').addEventListener('change', e => {
      state.sort = e.target.value;
      state.browseLimit = PAGE_SIZE;
      renderBrowseList();
    });
    $('#browseMoreBtn').addEventListener('click', () => {
      state.browseLimit += PAGE_SIZE;
      renderBrowseList();
    });
    $('#searchMoreBtn').addEventListener('click', () => {
      state.searchLimit += 50;
      renderSearch();
    });

    // 全局数据复制按钮
    document.addEventListener('click', e => {
      const b = e.target.closest('[data-copy-target]');
      if (b) copy($('#' + b.dataset.copyTarget).textContent, '全套规则');
    });

    // 抽屉关闭
    $('#drawerClose').addEventListener('click', () => closeDrawer(true));
    $('#drawerBackdrop').addEventListener('click', () => closeDrawer(true));

    // 全局键盘快捷键
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape') {
        if (drawerTarget) { closeDrawer(true); return; }
        if (document.activeElement === $('#q') && $('#q').value) {
          state.q = '';
          $('#q').value = '';
          writeUrl(false);
          renderSearch();
        }
        return;
      }
      if (e.key === '/' && !e.metaKey && !e.ctrlKey && !e.altKey) {
        const tag = (document.activeElement?.tagName || '').toLowerCase();
        if (tag === 'input' || tag === 'textarea' || tag === 'select') return;
        e.preventDefault();
        $('#q').focus();
        $('#q').select();
      }
    });

    // 日志反馈交互
    $('#analyse').addEventListener('click', analyse);
    $('#clearTrace').addEventListener('click', () => {
      $('#traceInput').value = '';
      $('#fileLabel').textContent = '支持 .json / .jsonl / .csv / .txt';
      $('#feedbackSummary').hidden = true;
      $('#feedbackTableWrap').hidden = true;
      $('#copyMissing').disabled = true;
      lastResult = null;
    });
    $('#loadSample').addEventListener('click', () => {
      const sample = {
        requests: [
          {remoteHost: 'new-edge.openai.com:443', rule: 'FINAL', processPath: '/Applications/ChatGPT.app'},
          {remoteHost: 'new-edge.openai.com:443', rule: 'FINAL', processPath: '/Applications/ChatGPT.app'},
          {remoteHost: 'cdn-assets.cloudfront.net', rule: 'FINAL', processPath: '/Applications/Safari.app'},
          {remoteHost: 'unknown-app.example', rule: 'FINAL', processPath: '/Applications/Demo.app'},
          {remoteHost: 'chatgpt.com', rule: 'DOMAIN-SUFFIX', processPath: '/Applications/Safari.app'},
        ],
      };
      $('#traceInput').value = JSON.stringify(sample, null, 2);
      $('#fileLabel').textContent = '已填入示例请求（5 条）';
      analyse();
    });
    $('#copyMissing').addEventListener('click', () => lastResult && copy(FlowFeedback.markdown(lastResult, 'Surge 请求记录'), '缺失清单 Markdown'));

    const loadFile = file => {
      if (!file) return;
      $('#fileLabel').textContent = `已加载：${file.name}`;
      file.text().then(t => { $('#traceInput').value = t; analyse(); });
    };
    $('#traceFile').addEventListener('change', e => loadFile(e.target.files[0]));
    const drop = $('#drop');
    drop.addEventListener('dragover', e => { e.preventDefault(); drop.classList.add('over'); });
    drop.addEventListener('dragleave', () => drop.classList.remove('over'));
    drop.addEventListener('drop', e => { e.preventDefault(); drop.classList.remove('over'); loadFile(e.dataTransfer.files[0]); });

    window.addEventListener('hashchange', syncFromHash);
    syncFromHash();
  }

  init().catch(err => {
    const msg = '数据加载失败：' + err.message;
    $('#release').textContent = msg;
    const info = $('#browseInfo');
    if (info) info.textContent = msg;
  });
})();
