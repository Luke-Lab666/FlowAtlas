// Shared by the directory search and file viewer.
const ruleMatcher = (() => {
  // Exact IP queries test CIDR membership. Partial queries remain text searches.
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
  function ruleMatcher(q) {
    const addr = parseAddress(q);
    if (!addr) return (line) => line.toLowerCase().includes(q);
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

  return ruleMatcher;
})();
