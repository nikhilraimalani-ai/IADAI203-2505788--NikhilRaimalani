/* MindPatch AI planner, v2.
   A small, explainable rule engine plus pattern learning after 5 days.
   Same file runs in the app (browser) and in the tests and simulation (Node).

   Inputs  : mood (1-5), screen time today, social time, time of day, the user's routine
   Output  : tonight's plan (max 3 items), the reasons in plain words, and what it has learned */
(function (root) {
  const ACTS = {
    stretch: { label: "Stretch your back and neck", icon: "🙆" },
    water:   { label: "Refill your water bottle", icon: "💧" },
    breathe: { label: "Box breathing, 4 slow rounds", icon: "🫧" },
    walk:    { label: "Walk around the block", icon: "🚶" },
    music:   { label: "One song, eyes closed", icon: "🎧" },
    window:  { label: "Look out of a window for 20 s", icon: "🪟" },
    doodle:  { label: "Doodle for 5 minutes", icon: "✏️" }
  };
  // starting guesses for how likely each idea is to be done (before any data)
  const PRIOR = { stretch: .6, water: .55, breathe: .5, walk: .45, music: .45, window: .4, doodle: .35 };
  const PRIOR_WEIGHT = 4;          // how many "pretend tries" the starting guess is worth
  const LEARN_AFTER = 5;           // days of history before learning switches on
  const MAX_ITEMS = 3;             // G3: plans stay small
  const MAX_PUSH = 3;              // G2: at most 3 notifications a day
  const REST_AFTER = 3, REST_DAYS = 2; // G5: ignored 3 times in a row -> rests 2 days
  const DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];

  const r5 = m => Math.round(m / 5) * 5;
  function fmt(min) {
    min = ((Math.round(min) % 1440) + 1440) % 1440;
    let h = Math.floor(min / 60), m = min % 60, ap = h >= 12 ? "pm" : "am";
    h = h % 12 || 12;
    return `${h}:${String(m).padStart(2, "0")} ${ap}`;
  }
  const hm = (m) => `${Math.floor(m / 60)}h ${String(m % 60).padStart(2, "0")}m`;
  function median(a) {
    if (!a.length) return null;
    const s = [...a].sort((x, y) => x - y), k = s.length >> 1;
    return s.length % 2 ? s[k] : (s[k - 1] + s[k]) / 2;
  }
  const DEFAULT_PROFILE = {
    name: "Aanya", bedtime: 23 * 60 + 30, studyStart: 18 * 60, studyEnd: 21 * 60,
    screenGoal: 4 * 60, socialGoal: 60, quietEnd: 7 * 60
  };
  const quietStart = p => p.bedtime - 30;
  const defaultReminder = p => p.bedtime - 120;
  function inQuiet(t, p) {
    const qs = quietStart(p), qe = p.quietEnd;
    return qs < qe ? (t >= qs && t < qe) : (t >= qs || t < qe);
  }

  /* ---------- learning: needs 5 days ---------- */
  function learn(history) {
    const h = history || [];
    const out = { on: h.length >= LEARN_AFTER, days: h.length, scores: {}, order: Object.keys(ACTS), notes: [] };
    // L1 which break ideas this person actually does
    const tally = {};
    Object.keys(ACTS).forEach(k => tally[k] = { shown: 0, done: 0 });
    h.forEach(d => (d.offered || []).forEach(o => { if (tally[o.act]) { tally[o.act].shown++; if (o.done) tally[o.act].done++; } }));
    Object.keys(ACTS).forEach(k => {
      out.scores[k] = (tally[k].done + PRIOR[k] * PRIOR_WEIGHT) / (tally[k].shown + PRIOR_WEIGHT);
    });
    out.tally = tally;
    if (!out.on) { out.order = Object.keys(ACTS).sort((a, b) => PRIOR[b] - PRIOR[a]); return out; }
    out.order = Object.keys(ACTS).sort((a, b) => out.scores[b] - out.scores[a] || PRIOR[b] - PRIOR[a]);
    out.notes.push(`Break ideas you actually do come first: ${out.order.slice(0, 3).map(k => ACTS[k].label.toLowerCase()).join(", ")}.`);
    // L2 when the dip usually comes (time the user reported feeling low, or their heaviest scroll)
    const dips = h.map(d => d.dipTime).filter(v => v != null);
    if (dips.length >= 3) {
      out.dipTime = r5(median(dips));
      out.notes.push(`Your energy usually dips around ${fmt(out.dipTime)}, so breaks are timed just before it.`);
    }
    // L3 the check-in reminder moves so the plan arrives before the dip
    const ci = h.map(d => d.checkin).filter(v => v != null);
    if (ci.length >= 3) {
      const usual = r5(median(ci) - 10);
      out.checkinTime = out.dipTime != null ? Math.min(usual, out.dipTime - 30) : usual;
      out.notes.push(out.dipTime != null && out.checkinTime < usual
        ? `Check-in reminder moved to ${fmt(out.checkinTime)}, so your plan is ready before the dip.`
        : `Check-in reminder moved to ${fmt(out.checkinTime)}, 10 minutes before you usually check in.`);
    }
    // L4 the hardest day of the week
    const byDay = {};
    h.forEach(d => { if (d.weekday != null) (byDay[d.weekday] = byDay[d.weekday] || []).push(d.mood); });
    const avg = a => a.reduce((x, y) => x + y, 0) / a.length;
    const all = avg(h.map(d => d.mood));
    let worst = null;
    Object.entries(byDay).forEach(([wd, ms]) => {
      if (ms.length >= 2 && avg(ms) <= all - 0.8 && (worst == null || avg(ms) < avg(byDay[worst]))) worst = +wd;
    });
    if (worst != null) {
      out.toughDay = worst;
      out.notes.push(`${DAYS[worst]}s tend to be harder for you, so that day's plan is gentler.`);
    }
    // G5 nudges ignored 3 times in a row rest for 2 days
    out.resting = {};
    const kinds = new Set(); h.forEach(d => (d.nudges || []).forEach(n => kinds.add(n.type)));
    kinds.forEach(type => {
      let streak = 0, lastDay = null;
      for (let i = h.length - 1; i >= 0; i--) {
        const ns = (h[i].nudges || []).filter(n => n.type === type);
        if (!ns.length) continue;
        if (ns.some(n => n.acted)) break;
        streak += ns.length; if (lastDay == null) lastDay = i;
      }
      if (streak >= REST_AFTER && h.length - 1 - lastDay < REST_DAYS) out.resting[type] = true;
    });
    // insight: mood on heavy vs light screen days (needs 3 of each)
    const heavy = h.filter(d => d.screen > (d.goal || DEFAULT_PROFILE.screenGoal)).map(d => d.mood);
    const light = h.filter(d => d.screen <= (d.goal || DEFAULT_PROFILE.screenGoal)).map(d => d.mood);
    if (heavy.length >= 3 && light.length >= 3) out.insight = { heavy: +avg(heavy).toFixed(1), light: +avg(light).toFixed(1), nHeavy: heavy.length, nLight: light.length };
    return out;
  }

  /* ---------- the plan ---------- */
  function buildPlan(today, profile, history) {
    const p = Object.assign({}, DEFAULT_PROFILE, profile || {});
    const h = history || [];
    const L = learn(h);
    const mood = Math.round(today.mood), screen = today.screen, social = today.social || 0, now = today.now;
    const tough = L.on && L.toughDay != null && today.weekday === L.toughDay;
    const fired = [], items = [];
    const resting = L.resting || {};
    const add = (it) => items.push(it);
    const startAt = Math.max(r5(now + 10), now + 10);

    // S1 safety comes before everything and can never be switched off
    const recent = h.slice(-2).map(d => d.mood).concat([mood]);
    if (recent.length === 3 && recent.every(m => m <= 2)) {
      fired.push({ id: "S1", why: "your mood has been low three check-ins in a row" });
      add({ id: "S1", kind: "support", title: "Talk to someone today", time: null, mins: null,
        detail: "A friend, a parent, a teacher you trust. Tele MANAS is free and open all day: call 14416.", acts: [] });
    }
    // the break: R1 is the brief's rule
    let brk = null;
    if (mood < 3 && screen > 120) brk = { id: "R1", mins: tough ? 25 : 20, why: `your mood is ${mood}/5 and you've had ${hm(screen)} on screens` };
    else if (mood >= 3 && screen > p.screenGoal) brk = { id: "R2", mins: tough ? 15 : 10, why: `${hm(screen)} on screens is over your ${hm(p.screenGoal)} goal` };
    if (brk && !resting.break) {
      let at = startAt, timing = "soon";
      if (L.on && L.dipTime != null && L.dipTime - 15 >= now + 10 && L.dipTime - 15 < p.bedtime - 60) { at = L.dipTime - 15; timing = "learned"; }
      const ideas = L.order.slice(0, 3);
      const fresh = L.on ? Object.keys(ACTS).filter(k => !ideas.includes(k)).sort((a, b) => L.tally[a].shown - L.tally[b].shown || PRIOR[b] - PRIOR[a])[0] : null;
      fired.push({ id: brk.id, why: brk.why });
      if (timing === "learned") fired.push({ id: "L2", why: `you usually dip around ${fmt(L.dipTime)}, so the break comes first` });
      add({ id: brk.id, kind: "break", title: `${brk.mins}-min phone-free break`, time: at, mins: brk.mins,
        detail: "Phone face-down. Pick any of these:", acts: ideas, fresh });
    } else if (brk && resting.break) {
      fired.push({ id: "G5", why: "you skipped breaks 3 times in a row, so they are resting for 2 days" });
    }
    // R3: a good day gets noticed, not a lecture
    if (mood >= 4 && screen <= p.screenGoal) fired.push({ id: "R3", why: `good mood and screen time under your goal`, praise: true });
    // R5 gratitude when low
    if (mood < 3) {
      fired.push({ id: "R5", why: "writing down one good thing helps on low days" });
      add({ id: "R5", kind: "journal", title: "Write one good thing", time: null, mins: 2, detail: "Even a small one. Patch will keep it private.", acts: [] });
    }
    // R6 focus when study is still to come, or a deadline is close
    const studyLeft = now < p.studyEnd;
    if ((studyLeft || (today.deadlineDays != null && today.deadlineDays <= 3)) && !resting.focus) {
      const at = Math.max(startAt, items.some(i => i.kind === "break") ? (items.find(i => i.kind === "break").time + items.find(i => i.kind === "break").mins + 5) : startAt);
      if (at + 25 <= quietStart(p)) {
        fired.push({ id: "R6", why: today.deadlineDays != null && today.deadlineDays <= 3 ? `a deadline in ${today.deadlineDays} day${today.deadlineDays === 1 ? "" : "s"}` : "study time is still ahead tonight" });
        add({ id: "R6", kind: "focus", title: "25-min focus block", time: r5(at), mins: 25, detail: "Phone in another room. Patch mutes everything except calls.", acts: [] });
      }
    }
    // R4 social budget
    if (social > p.socialGoal && !resting.social) {
      fired.push({ id: "R4", why: `${hm(social)} on social apps is over your ${p.socialGoal}-min budget` });
      add({ id: "R4", kind: "social", title: "Social apps rest till morning", time: null, mins: null, detail: "Patch adds a 5-second pause before Instagram and YouTube open. You can always continue.", acts: [] });
    }
    // R7 wind-down: every evening plan ends with it
    if (now < quietStart(p)) {
      fired.push({ id: "R7", why: `bedtime is ${fmt(p.bedtime)}` });
      add({ id: "R7", kind: "wind", title: "Phone on the charger", time: quietStart(p), mins: null, detail: "Outside your room if you can. Quiet hours start, no notifications.", acts: [] });
    }
    // G1 quiet hours: nothing with a time inside quiet hours except the wind-down
    let plan = items.filter(i => i.time == null || i.kind === "wind" || !inQuiet(i.time, p) );
    // G3 keep it small
    const dropped = plan.slice(MAX_ITEMS).map(i => i.id);
    plan = plan.slice(0, MAX_ITEMS);
    plan.sort((a, b) => (a.kind === "support" ? -1 : 0) - (b.kind === "support" ? -1 : 0) || (a.time ?? 9999) - (b.time ?? 9999));
    const kept = new Set(plan.map(i => i.id).concat(["L2"]));
    const reasons = fired.filter(f => !f.praise && kept.has(f.id)).map(f => ({ id: f.id, text: f.why }));
    return { plan, fired, dropped, learned: L, tough, why: whyText(fired, mood, screen, tough), reasons, mood, screen };
  }

  function whyText(fired, mood, screen, tough) {
    const parts = fired.filter(f => !f.praise && f.id !== "G5").map(f => f.why);
    const praise = fired.find(f => f.praise);
    let s = praise ? "Nice one: good mood and you're under your screen goal. " : "";
    if (parts.length) s += "Patch planned this because " + parts.slice(0, 3).join("; ") + ".";
    if (tough) s += " Today is usually a harder day for you, so the break is a little longer.";
    if (!parts.length && !praise) s = "Nothing to fix today. Enjoy your evening.";
    return s.trim();
  }

  /* ---------- notifications during the day ---------- */
  const NUDGES = {
    long: t => "5-minute breathing break? You've been on screens for 50 minutes straight.",
    checkin: t => "Quick check-in? It takes 10 seconds.",
    walk: t => "The sun's out. Take a tech-free walk?",
    wind: t => "15 minutes to quiet hours. Time to put the phone on the charger."
  };
  function liveNudge(type, t, profile, sentToday, history) {
    const p = Object.assign({}, DEFAULT_PROFILE, profile || {});
    const L = learn(history || []);
    if (inQuiet(t, p) ) return { send: false, why: "G1: quiet hours" };
    if (t >= p.studyStart && t < p.studyEnd && type !== "checkin") return { send: false, why: "G1: inside a study block" };
    if ((sentToday || 0) >= MAX_PUSH) return { send: false, why: "G2: already 3 today" };
    if (L.resting && L.resting[type]) return { send: false, why: "G5: ignored 3 times, resting" };
    return { send: true, text: NUDGES[type](t), why: "ok", actions: ["Start", "Not now"] };
  }

  const api = { ACTS, PRIOR, buildPlan, learn, liveNudge, fmt, hm, DEFAULT_PROFILE, DAYS, LEARN_AFTER, MAX_ITEMS, inQuiet, defaultReminder: p => defaultReminder(Object.assign({}, DEFAULT_PROFILE, p || {})) };
  if (typeof module !== "undefined") module.exports = api; else root.MindPatchAI = api;
})(typeof window !== "undefined" ? window : globalThis);
