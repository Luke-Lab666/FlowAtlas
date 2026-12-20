// Shared by the directory search and file viewer.
const ruleMatcher = (() => {
  const HOST_RE = /^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+$/;

  function normalizeQuery(raw) {
    let text = String(raw || '').trim().toLowerCase();
    if (!text) return '';
    // Strip URL credentials, port, path, query and fragment before matching.
    // Keep bare networks such as 1.1.1.0/24 or 240e::/18 intact.
    const cidr = /^[0-9a-f.:]+\/\d{1,3}$/i.test(text) && parseAddress(text.split('/')[0]);
    if (!cidr && !parseAddress(text) && (text.includes('://') ||
        text.startsWith('[') || /^[^\s/?#]+\.[^\s/?#]+(?:[/?#]|:\d+)/.test(text))) {
      try {
        const parsed = new URL(text.includes('://') ? text : 'https://' + text);
        text = parsed.hostname.toLowerCase().replace(/^\[|\]$/g, '');
      } catch (_) {
        // Never expose or match fragments of malformed URLs as hostnames.
        return 'invalid host input';
      }
    }
    if (text.endsWith('.') && text.length > 1) text = text.slice(0, -1);
    return text;
  }

  // Exact IP queries test CIDR membership. Hostname queries also match covering DOMAIN-SUFFIX rules.
  function parseAddress(text) {
    if (text.includes(':')) {
      const halves = text.split('::');
      if (halves.length > 2) return null;
      const parts = halves.map((part) => part ? part.split(':') : []);
      const missing = 8 - parts.flat().length;
      if (halves.length === 1 ? missing !== 0 : missing < 1) return null;
      const words = parts[0].concat(Array(missing).fill('0'), parts[1] || []);
      if (!words.every((w) => /^[0-9a-f]{1,4}$/i.test(w))) return null;
      return { bits: 128, value: BigInt('0x' + words.map((w) => w.padStart(4, '0')).join('')) };
    }
    const bytes = text.split('.');
    if (bytes.length !== 4 || bytes.some((b) => !/^(0|[1-9]\d{0,2})$/.test(b) || +b > 255)) return null;
    return { bits: 32, value: BigInt(bytes.reduce((n, b) => n * 256 + +b, 0)) };
  }

  const subnetCache = new Map();
  function ruleMatcher(rawQuery) {
    const q = normalizeQuery(rawQuery);
    if (!q) return () => true;
    const addr = parseAddress(q);
    if (addr) {
      return (line) => {
        if (!line.startsWith('IP-CIDR')) return false;
        let subnet = subnetCache.get(line);
        if (!subnet) {
          const [base, prefix] = line.split(',')[1].split('/');
          subnet = parseAddress(base);
          subnet.shift = BigInt(subnet.bits - Number(prefix));
          subnetCache.set(line, subnet);
        }
        return addr.bits === subnet.bits && ((addr.value ^ subnet.value) >> subnet.shift) === 0n;
      };
    }
    if (HOST_RE.test(q)) {
      return (line) => {
        const [kind, value] = line.toLowerCase().split(',', 2);
        if (kind === 'domain') return value === q;
        return kind === 'domain-suffix' && (q === value || q.endsWith('.' + value));
      };
    }
    if (q.includes('/') && parseAddress(q.split('/')[0])) {
      return (line) => line.startsWith('IP-CIDR') && line.split(',')[1].toLowerCase() === q;
    }
    return (line) => line.toLowerCase().includes(q);
  }

  ruleMatcher.isTarget = (raw) => {
    const q = normalizeQuery(raw);
    return HOST_RE.test(q) || Boolean(parseAddress(q));
  };

  ruleMatcher.shareable = (raw) => {
    const text = String(raw || '').trim();
    if (!text) return '';
    if (ruleMatcher.isTarget(text)) return normalizeQuery(text);
    if (/^[0-9a-f.:]+\/\d{1,3}$/i.test(text) && parseAddress(text.split('/')[0])) return text;
    return /^[\p{L}\p{N} ._-]{1,80}$/u.test(text) ? text : '';
  };
  ruleMatcher.parseAddress = parseAddress;
  ruleMatcher.normalize = normalizeQuery;
  return ruleMatcher;
})();
