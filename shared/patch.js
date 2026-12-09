/* Patch, the MindPatch mascot. An original character: a soft round blob with a sprout.
   patchSVG({mood: 1..5 (decimals allowed), size, gear: [...], level: 0..4, id})
   mood changes colour, eyes, brows, mouth, cheeks and how the sprout stands.
   level (0..4) is the sprout's growth from the habit tracker. gear are unlockable extras. */
(function (root) {
  const STOPS = [
    [1, [143, 165, 245]], [2, [179, 156, 255]], [3, [255, 211, 107]], [4, [127, 221, 176]], [5, [255, 158, 125]]
  ];
  function lerp(a, b, t) { return a + (b - a) * t; }
  function moodColour(m) {
    m = Math.max(1, Math.min(5, m));
    for (let i = 0; i < STOPS.length - 1; i++) {
      const [ma, ca] = STOPS[i], [mb, cb] = STOPS[i + 1];
      if (m <= mb) { const t = (m - ma) / (mb - ma); return ca.map((v, k) => Math.round(lerp(v, cb[k], t))); }
    }
    return STOPS[4][1];
  }
  const rgb = (c, f = 1) => `rgb(${c.map(v => Math.round(Math.min(255, v * f))).join(",")})`;
  const mix = (c, w, t) => c.map((v, k) => Math.round(lerp(v, w[k], t)));
  const MOOD_WORDS = ["", "Really low", "A bit low", "Okay", "Good", "Great"];

  function patchSVG(o = {}) {
    const m = Math.max(1, Math.min(5, o.mood == null ? 4 : o.mood));
    const size = o.size || 160, id = o.id || ("p" + Math.random().toString(36).slice(2, 7));
    const gear = o.gear || [], level = o.level == null ? 2 : o.level;
    const k = (m - 3) / 2;                       // -1 sad .. 1 happy
    const body = moodColour(Math.round(m)), dark = mix(body, [42, 35, 66], 0.35), light = mix(body, [255, 255, 255], 0.55);
    const squish = lerp(1.06, 0.97, (m - 1) / 4); // low mood: wider and flatter
    const top = lerp(48, 34, (m - 1) / 4);
    const bodyPath = `M100 ${top} C${150 * 1} ${top} ${100 + 82 * squish} 70 ${100 + 82 * squish} 118 C${100 + 82 * squish} 166 148 188 100 188 C52 188 ${100 - 82 * squish} 166 ${100 - 82 * squish} 118 C${100 - 82 * squish} 70 50 ${top} 100 ${top}Z`;
    // sprout: droops when mood is low, grows with level
    const stemH = 16 + level * 6, droop = lerp(18, 0, (m - 1) / 4);
    const sx = 100, sy = top + 2, tipx = sx + droop * 0.9, tipy = sy - stemH + droop * 0.45;
    const leaf = (dir, s) => `<path d="M${tipx} ${tipy} q${dir * 16 * s} ${-12 * s} ${dir * 30 * s} ${-2 * s} q${-dir * 12 * s} ${14 * s} ${-dir * 30 * s} ${2 * s}Z" fill="#2FB277" stroke="#1C7A4F" stroke-width="2.4" stroke-linejoin="round"/>`;
    const flower = level >= 4 ? `<g transform="translate(${tipx} ${tipy - 6})">${[0, 72, 144, 216, 288].map(a => `<ellipse cx="0" cy="-7" rx="5" ry="7" fill="#FF8FB1" transform="rotate(${a})"/>`).join("")}<circle r="4.5" fill="#FFD95E"/></g>` : "";
    const sprout = `<path d="M${sx} ${sy} Q${sx + droop * 0.2} ${sy - stemH * 0.6} ${tipx} ${tipy}" fill="none" stroke="#1C7A4F" stroke-width="4" stroke-linecap="round"/>` +
      leaf(-1, 0.8 + level * 0.08) + (level >= 1 ? leaf(1, 0.75 + level * 0.08) : "") + flower;
    // eyes
    let eyes;
    const ey = 112;
    if (m >= 4.6) {
      eyes = [74, 126].map(x => `<path d="M${x - 10} ${ey + 3} Q${x} ${ey - 9} ${x + 10} ${ey + 3}" fill="none" stroke="#2A2342" stroke-width="5" stroke-linecap="round"/>`).join("");
    } else {
      const look = m < 2 ? 3 : 0, ry = lerp(9, 12, (m - 1) / 4);
      eyes = [74, 126].map(x => `<g class="eye"><ellipse cx="${x}" cy="${ey + look}" rx="9" ry="${ry}" fill="#2A2342"/><circle cx="${x + 3}" cy="${ey - 4 + look}" r="3.2" fill="#fff"/></g>`).join("");
    }
    const brows = m < 2.6 ? [[74, 1], [126, -1]].map(([x, d]) => `<path d="M${x - 11} ${ey - 20 + d * 0 - (d > 0 ? 0 : 4)} L${x + 11} ${ey - 20 - (d > 0 ? 4 : 0)}" stroke="#2A2342" stroke-width="4" stroke-linecap="round" opacity="${lerp(1, 0, (m - 1) / 1.6)}"/>`).join("") : "";
    // mouth
    const my = 140, mw = lerp(12, 20, (m - 1) / 4);
    let mouth;
    if (m >= 4.2) {
      mouth = `<path d="M${100 - mw} ${my - 2} Q100 ${my + 22} ${100 + mw} ${my - 2} Z" fill="#7A2E3F" stroke="#2A2342" stroke-width="3.5" stroke-linejoin="round"/><path d="M${100 - mw * 0.5} ${my + 8} Q100 ${my + 2} ${100 + mw * 0.5} ${my + 8} Q100 ${my + 16} ${100 - mw * 0.5} ${my + 8}Z" fill="#FF8FA3"/>`;
    } else {
      mouth = `<path d="M${100 - mw} ${my} Q100 ${my + k * 18} ${100 + mw} ${my}" fill="none" stroke="#2A2342" stroke-width="4.5" stroke-linecap="round"/>`;
    }
    const cheeks = [62, 138].map(x => `<ellipse cx="${x}" cy="132" rx="10" ry="6.5" fill="#FF7E9D" opacity="${lerp(0.12, 0.55, (m - 1) / 4).toFixed(2)}"/>`).join("");
    const drop = m < 1.6 ? `<path d="M152 92 q-7 11 0 15 q7 -4 0 -15Z" fill="#8FD0FF" stroke="#2F7FE0" stroke-width="2"/>` : "";
    const sparkle = m >= 4.6 ? `<g fill="#FFD95E" stroke="#B57D00" stroke-width="1.5"><path d="M30 60 l3 8 8 3 -8 3 -3 8 -3 -8 -8 -3 8 -3Z"/><path d="M168 50 l2 6 6 2 -6 2 -2 6 -2 -6 -6 -2 6 -2Z"/></g>` : "";
    const scarf = gear.includes("scarf") ? `<path d="M40 150 Q100 178 160 150 L162 164 Q100 194 38 164Z" fill="#FF7A59" stroke="#2A2342" stroke-width="3"/><path d="M128 168 l10 26 -16 2 -6 -24Z" fill="#FF7A59" stroke="#2A2342" stroke-width="3"/>` : "";
    const phones = gear.includes("headphones") ? `<path d="M30 112 Q30 46 100 46 Q170 46 170 112" fill="none" stroke="#2A2342" stroke-width="7"/><rect x="18" y="100" width="22" height="34" rx="10" fill="#6C4CF1" stroke="#2A2342" stroke-width="3"/><rect x="160" y="100" width="22" height="34" rx="10" fill="#6C4CF1" stroke="#2A2342" stroke-width="3"/>` : "";
    const glasses = gear.includes("glasses") ? `<g fill="rgba(255,255,255,.25)" stroke="#2A2342" stroke-width="3.5"><circle cx="74" cy="112" r="17"/><circle cx="126" cy="112" r="17"/><path d="M91 110 Q100 104 109 110" fill="none"/></g>` : "";
    const beanie = gear.includes("beanie") ? `<path d="M50 ${top + 26} Q100 ${top - 40} 150 ${top + 26} Z" fill="#2F7FE0" stroke="#2A2342" stroke-width="3"/><rect x="44" y="${top + 18}" width="112" height="16" rx="8" fill="#A8D8FF" stroke="#2A2342" stroke-width="3"/>` : "";
    return `<svg class="patch" viewBox="0 -24 200 234" width="${size}" height="${size * 1.17}" role="img" aria-label="Patch, feeling ${MOOD_WORDS[Math.round(m)].toLowerCase()}">
<defs><radialGradient id="${id}g" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="${rgb(light)}"/><stop offset=".55" stop-color="${rgb(body)}"/><stop offset="1" stop-color="${rgb(mix(body, [42, 35, 66], 0.12))}"/></radialGradient></defs>
<ellipse cx="100" cy="198" rx="${62 * squish}" ry="8" fill="rgba(42,35,66,.12)"/>
${beanie ? "" : sprout}
<path d="${bodyPath}" fill="url(#${id}g)" stroke="${rgb(dark)}" stroke-width="4"/>
<ellipse cx="72" cy="${top + 26}" rx="18" ry="9" fill="#fff" opacity=".45" transform="rotate(-20 72 ${top + 26})"/>
${scarf}${phones}${beanie}
<g class="face">${cheeks}${brows}${eyes}${glasses}${mouth}</g>${drop}${sparkle}
</svg>`;
  }
  const api = { patchSVG, moodColour: m => rgb(moodColour(m)), MOOD_WORDS };
  if (typeof module !== "undefined") module.exports = api; else Object.assign(root, api);
})(typeof window !== "undefined" ? window : globalThis);
