// Shared by the directory search and file viewer.
const ruleMatcher = (() => {
  const HOST_RE = /^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+$/;

  function normalizeQuery(raw) {
    let text = String(raw || '').trim().toLowerCase();
    if (!text) return '';
    if (text.includes('://')) {
      try {
        text = new URL(text).hostname.toLowerCase();
      } catch (_) {
        text = text.replace(/^[a-z][a-z0-9+.-]*:\/\//, '').split(/[/?#]/)[0];
      }
    } else if (text.startsWith('[') && text.includes(']')) {
      text = text.slice(1, text.indexOf(']'));
    } else {
      // Handle host:port or host/path without breaking IPv6 or CIDR queries.
      if (!text.includes(':') && text.includes('/') && !/^\d+\.\d+\.\d+\.\d+\/\d+$/.test(text)) {
        text = text.split(/[/?#]/)[0];
      }
      const colonIdx = text.indexOf(':');
      if (colonIdx > 0 && colonIdx === text.lastIndexOf(':')) {
        const port = text.slice(colonIdx + 1);
        if (/^\d{1,5}$/.test(port)) text = text.slice(0, colonIdx);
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
    const isHost = HOST_RE.test(q);
    const suffixPrefix = 'DOMAIN-SUFFIX,';
    return (line) => {
      if (line.toLowerCase().includes(q)) return true;
      if (!isHost || !line.startsWith(suffixPrefix)) return false;
      const suffix = line.slice(suffixPrefix.length).toLowerCase();
      return q === suffix || q.endsWith('.' + suffix);
    };
  }

  ruleMatcher.normalize = normalizeQuery;
  return ruleMatcher;
})();
