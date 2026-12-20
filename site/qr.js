/* Pure vanilla JS QR Code SVG generator (ISO/IEC 18004, Versions 1-14, EC Level M, Byte mode). */
(() => {
  const GF_EXP = new Uint8Array(512);
  const GF_LOG = new Uint8Array(256);
  (() => {
    let x = 1;
    for (let i = 0; i < 255; i += 1) {
      GF_EXP[i] = x;
      GF_LOG[x] = i;
      x <<= 1;
      if (x & 0x100) x ^= 0x11d;
    }
    for (let i = 255; i < 512; i += 1) {
      GF_EXP[i] = GF_EXP[i - 255];
    }
  })();

  function gfMul(a, b) {
    if (a === 0 || b === 0) return 0;
    return GF_EXP[GF_LOG[a] + GF_LOG[b]];
  }

  function rsGenerator(degree) {
    let poly = [1];
    for (let i = 0; i < degree; i += 1) {
      const next = new Array(poly.length + 1).fill(0);
      const factor = GF_EXP[i];
      for (let j = 0; j < poly.length; j += 1) {
        next[j] ^= poly[j];
        next[j + 1] ^= gfMul(poly[j], factor);
      }
      poly = next;
    }
    return poly;
  }

  function rsCompute(data, ecCount) {
    const gen = rsGenerator(ecCount);
    const rem = new Uint8Array(ecCount);
    for (let i = 0; i < data.length; i += 1) {
      const factor = data[i] ^ rem[0];
      rem.copyWithin(0, 1);
      rem[ecCount - 1] = 0;
      if (factor !== 0) {
        for (let j = 0; j < ecCount; j += 1) {
          rem[j] ^= gfMul(gen[j + 1], factor);
        }
      }
    }
    return rem;
  }

  // [ecPerBlock, g1Blocks, g1Data, g2Blocks, g2Data] for Versions 1..14 at EC Level M
  const VER_M = [
    null,
    [10, 1, 16, 0, 0],
    [16, 1, 28, 0, 0],
    [26, 1, 44, 0, 0],
    [18, 2, 32, 0, 0],
    [24, 2, 43, 0, 0],
    [16, 4, 27, 0, 0],
    [18, 4, 31, 0, 0],
    [22, 2, 38, 2, 39],
    [22, 3, 36, 2, 37],
    [26, 4, 43, 1, 44],
    [30, 1, 50, 4, 51],
    [22, 6, 36, 2, 37],
    [22, 8, 37, 1, 38],
    [24, 4, 40, 5, 41],
  ];

  const ALIGN_POS = [
    null,
    [],
    [6, 18],
    [6, 22],
    [6, 26],
    [6, 30],
    [6, 34],
    [6, 22, 38],
    [6, 24, 42],
    [6, 26, 46],
    [6, 28, 50],
    [6, 30, 54],
    [6, 32, 58],
    [6, 34, 62],
    [6, 26, 46, 66],
  ];

  function toUtf8Bytes(text) {
    if (typeof TextEncoder !== 'undefined') {
      return Array.from(new TextEncoder().encode(text));
    }
    const out = [];
    for (let i = 0; i < text.length; i += 1) {
      out.push(text.charCodeAt(i) & 0xff);
    }
    return out;
  }

  function pickVersion(byteLen) {
    for (let v = 1; v < VER_M.length; v += 1) {
      const [, g1b, g1d, g2b, g2d] = VER_M[v];
      const totalDataBytes = g1b * g1d + g2b * g2d;
      const countBits = v <= 9 ? 8 : 16;
      const neededBits = 4 + countBits + byteLen * 8;
      if (neededBits <= totalDataBytes * 8) return v;
    }
    throw new Error('QR payload exceeds supported length');
  }

  function encodeData(bytes, version) {
    const [ecPerBlock, g1b, g1d, g2b, g2d] = VER_M[version];
    const totalDataBytes = g1b * g1d + g2b * g2d;
    const totalDataBits = totalDataBytes * 8;
    const bits = [];

    function pushBits(val, len) {
      for (let i = len - 1; i >= 0; i -= 1) {
        bits.push((val >>> i) & 1);
      }
    }

    pushBits(0b0100, 4); // Byte mode
    pushBits(bytes.length, version <= 9 ? 8 : 16);
    for (const b of bytes) pushBits(b, 8);

    const termLen = Math.min(4, totalDataBits - bits.length);
    for (let i = 0; i < termLen; i += 1) bits.push(0);
    while (bits.length % 8 !== 0) bits.push(0);

    const dataCodewords = [];
    for (let i = 0; i < bits.length; i += 8) {
      let byte = 0;
      for (let j = 0; j < 8; j += 1) byte = (byte << 1) | bits[i + j];
      dataCodewords.push(byte);
    }

    const pads = [0xec, 0x11];
    let padIdx = 0;
    while (dataCodewords.length < totalDataBytes) {
      dataCodewords.push(pads[padIdx & 1]);
      padIdx += 1;
    }

    const blocks = [];
    const ecBlocks = [];
    let offset = 0;
    const groupSpecs = [
      [g1b, g1d],
      [g2b, g2d],
    ];
    for (const [count, len] of groupSpecs) {
      for (let i = 0; i < count; i += 1) {
        const block = dataCodewords.slice(offset, offset + len);
        offset += len;
        blocks.push(block);
        ecBlocks.push(rsCompute(block, ecPerBlock));
      }
    }

    const interleaved = [];
    const maxDataLen = Math.max(g1d, g2d);
    for (let i = 0; i < maxDataLen; i += 1) {
      for (const block of blocks) {
        if (i < block.length) interleaved.push(block[i]);
      }
    }
    for (let i = 0; i < ecPerBlock; i += 1) {
      for (const ec of ecBlocks) interleaved.push(ec[i]);
    }
    return interleaved;
  }

  function bchFormatInfo(mask) {
    // EC level M = 00
    const data = mask & 7;
    let rem = data << 10;
    for (let i = 14; i >= 10; i -= 1) {
      if ((rem >>> i) & 1) rem ^= 0x537 << (i - 10);
    }
    return ((data << 10) | rem) ^ 0x5412;
  }

  function bchVersionInfo(version) {
    let rem = version << 12;
    for (let i = 17; i >= 12; i -= 1) {
      if ((rem >>> i) & 1) rem ^= 0x1f25 << (i - 12);
    }
    return (version << 12) | rem;
  }

  function buildBaseMatrix(version) {
    const size = version * 4 + 17;
    const modules = Array.from({ length: size }, () => new Uint8Array(size));
    const isFunc = Array.from({ length: size }, () => new Uint8Array(size));

    function setFunc(r, c, dark) {
      if (r < 0 || r >= size || c < 0 || c >= size) return;
      modules[r][c] = dark ? 1 : 0;
      isFunc[r][c] = 1;
    }

    function drawFinder(top, left) {
      for (let dr = -1; dr <= 7; dr += 1) {
        for (let dc = -1; dc <= 7; dc += 1) {
          const r = top + dr;
          const c = left + dc;
          if (r < 0 || r >= size || c < 0 || c >= size) continue;
          const inBox = dr >= 0 && dr <= 6 && dc >= 0 && dc <= 6;
          const dark = inBox && (
            dr === 0 || dr === 6 || dc === 0 || dc === 6
            || (dr >= 2 && dr <= 4 && dc >= 2 && dc <= 4)
          );
          setFunc(r, c, dark);
        }
      }
    }

    drawFinder(0, 0);
    drawFinder(0, size - 7);
    drawFinder(size - 7, 0);

    // Alignment patterns
    const pos = ALIGN_POS[version];
    for (let i = 0; i < pos.length; i += 1) {
      for (let j = 0; j < pos.length; j += 1) {
        const cr = pos[i];
        const cc = pos[j];
        if ((i === 0 && j === 0) || (i === 0 && j === pos.length - 1) || (i === pos.length - 1 && j === 0)) {
          continue;
        }
        for (let dr = -2; dr <= 2; dr += 1) {
          for (let dc = -2; dc <= 2; dc += 1) {
            const dark = Math.max(Math.abs(dr), Math.abs(dc)) !== 1;
            setFunc(cr + dr, cc + dc, dark);
          }
        }
      }
    }

    // Timing patterns
    for (let i = 8; i < size - 8; i += 1) {
      if (!isFunc[6][i]) setFunc(6, i, (i & 1) === 0);
      if (!isFunc[i][6]) setFunc(i, 6, (i & 1) === 0);
    }

    // Reserve format info areas & dark module
    for (let i = 0; i <= 8; i += 1) {
      if (i !== 6) {
        setFunc(8, i, false);
        setFunc(i, 8, false);
      }
    }
    for (let i = size - 8; i < size; i += 1) {
      setFunc(8, i, false);
      setFunc(i, 8, false);
    }
    setFunc(size - 8, 8, true);

    // Version info areas (versions >= 7)
    if (version >= 7) {
      const vBits = bchVersionInfo(version);
      for (let i = 0; i < 18; i += 1) {
        const bit = ((vBits >>> i) & 1) === 1;
        const r = Math.floor(i / 3);
        const c = size - 11 + (i % 3);
        setFunc(r, c, bit);
        setFunc(c, r, bit);
      }
    }

    return { size, modules, isFunc };
  }

  function placeData(base, codewords) {
    const { size, modules, isFunc } = base;
    let bitIdx = 0;
    const totalBits = codewords.length * 8;
    let upward = true;
    for (let right = size - 1; right >= 1; right -= 2) {
      if (right === 6) right = 5;
      for (let step = 0; step < size; step += 1) {
        const r = upward ? size - 1 - step : step;
        for (let dx = 0; dx < 2; dx += 1) {
          const c = right - dx;
          if (isFunc[r][c]) continue;
          let bit = 0;
          if (bitIdx < totalBits) {
            bit = (codewords[bitIdx >>> 3] >>> (7 - (bitIdx & 7))) & 1;
            bitIdx += 1;
          }
          modules[r][c] = bit;
        }
      }
      upward = !upward;
    }
  }

  function maskBit(mask, r, c) {
    switch (mask) {
      case 0: return (r + c) % 2 === 0;
      case 1: return r % 2 === 0;
      case 2: return c % 3 === 0;
      case 3: return (r + c) % 3 === 0;
      case 4: return (Math.floor(r / 2) + Math.floor(c / 3)) % 2 === 0;
      case 5: return ((r * c) % 2) + ((r * c) % 3) === 0;
      case 6: return (((r * c) % 2) + ((r * c) % 3)) % 2 === 0;
      case 7: return (((r + c) % 2) + ((r * c) % 3)) % 2 === 0;
      default: return false;
    }
  }

  function applyFormat(modules, size, mask) {
    const bits = bchFormatInfo(mask);
    for (let i = 0; i <= 5; i += 1) modules[8][i] = (bits >>> (14 - i)) & 1;
    modules[8][7] = (bits >>> 8) & 1;
    modules[8][8] = (bits >>> 7) & 1;
    modules[7][8] = (bits >>> 6) & 1;
    for (let i = 9; i < 15; i += 1) modules[14 - i][8] = (bits >>> (14 - i)) & 1;

    for (let i = 0; i < 8; i += 1) modules[8][size - 1 - i] = (bits >>> i) & 1;
    for (let i = 8; i < 15; i += 1) modules[size - 15 + i][8] = (bits >>> i) & 1;
    modules[size - 8][8] = 1;
  }

  function scoreMatrix(modules, size) {
    let penalty = 0;
    // Rule 1: adjacent runs >= 5
    for (let r = 0; r < size; r += 1) {
      let run = 1;
      for (let c = 1; c < size; c += 1) {
        if (modules[r][c] === modules[r][c - 1]) {
          run += 1;
          if (run === 5) penalty += 3;
          else if (run > 5) penalty += 1;
        } else {
          run = 1;
        }
      }
    }
    for (let c = 0; c < size; c += 1) {
      let run = 1;
      for (let r = 1; r < size; r += 1) {
        if (modules[r][c] === modules[r - 1][c]) {
          run += 1;
          if (run === 5) penalty += 3;
          else if (run > 5) penalty += 1;
        } else {
          run = 1;
        }
      }
    }
    // Rule 2: 2x2 blocks
    for (let r = 0; r < size - 1; r += 1) {
      for (let c = 0; c < size - 1; c += 1) {
        const v = modules[r][c];
        if (v === modules[r][c + 1] && v === modules[r + 1][c] && v === modules[r + 1][c + 1]) {
          penalty += 3;
        }
      }
    }
    // Rule 4: dark ratio
    let dark = 0;
    for (let r = 0; r < size; r += 1) {
      for (let c = 0; c < size; c += 1) dark += modules[r][c];
    }
    const pct = (dark * 100) / (size * size);
    penalty += Math.floor(Math.abs(pct - 50) / 5) * 10;
    return penalty;
  }

  function generateMatrix(text) {
    const bytes = toUtf8Bytes(text);
    const version = pickVersion(bytes.length);
    const codewords = encodeData(bytes, version);
    const base = buildBaseMatrix(version);
    placeData(base, codewords);

    let bestModules = null;
    let bestScore = Infinity;
    for (let mask = 0; mask < 8; mask += 1) {
      const candidate = base.modules.map((row) => Uint8Array.from(row));
      for (let r = 0; r < base.size; r += 1) {
        for (let c = 0; c < base.size; c += 1) {
          if (!base.isFunc[r][c] && maskBit(mask, r, c)) {
            candidate[r][c] ^= 1;
          }
        }
      }
      applyFormat(candidate, base.size, mask);
      const s = scoreMatrix(candidate, base.size);
      if (s < bestScore) {
        bestScore = s;
        bestModules = candidate;
      }
    }
    return { size: base.size, version, modules: bestModules };
  }

  function toSvg(text, quietZone = 4) {
    const { size, modules } = generateMatrix(text);
    const total = size + quietZone * 2;
    const parts = [];
    for (let r = 0; r < size; r += 1) {
      let c = 0;
      while (c < size) {
        if (!modules[r][c]) {
          c += 1;
          continue;
        }
        const start = c;
        while (c < size && modules[r][c]) c += 1;
        parts.push(`M${start + quietZone},${r + quietZone}h${c - start}v1h-${c - start}z`);
      }
    }
    return (
      `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${total} ${total}" ` +
      `shape-rendering="crispEdges" role="img" aria-label="Surge 模块导入二维码">` +
      `<rect width="${total}" height="${total}" fill="#ffffff"/>` +
      `<path d="${parts.join('')}" fill="#111214"/>` +
      `</svg>`
    );
  }

  const api = { generateMatrix, toSvg };
  if (typeof window !== 'undefined') window.FlowAtlasQR = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})();
