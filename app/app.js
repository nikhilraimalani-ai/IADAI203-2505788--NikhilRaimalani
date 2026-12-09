/* MindPatch working prototype. Plain JS, no build step. */
(() => {
const AI = window.MindPatchAI;
const V12 = window.MP_V >= 1.2, V11 = window.MP_V >= 1.1;
const $ = s => document.querySelector(s);
const I = {
  home: '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z"/>',
  plan: '<rect x="3" y="4" width="18" height="17" rx="3"/><path d="M3 9h18M8 2v4M16 2v4M7.5 13.5h3M7.5 17h6"/>',
  book: '<path d="M4 4.5A2.5 2.5 0 0 1 6.5 2H20v17H6.5A2.5 2.5 0 0 0 4 21.5z"/><path d="M4 21.5V4.5M9 7h7"/>',
  sprout: '<path d="M12 21v-8"/><path d="M12 13c0-4 3-7 8-7 0 4-3 7-8 7zM12 15c0-3.5-2.6-6-7-6 0 3.5 2.6 6 7 6z"/>',
  user: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
  back: '<path d="M15 5l-7 7 7 7"/>', close: '<path d="M6 6l12 12M18 6L6 18"/>', next: '<path d="M9 5l7 7-7 7"/>',
  check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>', spark: '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>',
  lock: '<rect x="4" y="11" width="16" height="10" rx="3"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>', phone: '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>',
  moon: '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>', bulb: '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
  chart: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>', heart: '<path d="M12 20s-7-4.4-9-9a5 5 0 0 1 9-3 5 5 0 0 1 9 3c-2 4.6-9 9-9 9z"/>',
  plus: '<path d="M12 5v14M5 12h14"/>', shuffle: '<path d="M16 3h5v5M4 20 21 3M21 16v5h-5M15 15l6 6M4 4l5 5"/>', bell: '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 8 3 8H3s3-1 3-8M10 20a2 2 0 0 0 4 0"/>',
  call: '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
  shield: '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>', timer: '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2 2M9 2h6"/>'
};
const ic = (n, cls = "") => `<svg class="icon ${cls}" viewBox="0 0 24 24" aria-hidden="true">${I[n]}</svg>`;
const fmt = AI.fmt, hm = AI.hm;
const MOODWORD = ["", "Really low", "A bit low", "Okay", "Good", "Great"];
const MOODCOL = ["", "#8FA5F5", "#B39CFF", "#FFD36B", "#7FDDB0", "#FF9E7D"];
const MOODTINT = ["", "#E3E9FF", "#EEE8FF", "#FFF3CF", "#DDF6EA", "#FFE6DB"];
const LEVELS = [["Seed", 0], ["Sprout", 100], ["Leafy", 250], ["Bud", 400], ["Bloom", 600]];
const GEAR_AT = { 2: "scarf", 3: "headphones", 4: "beanie" };
const PROFILE = Object.assign({}, AI.DEFAULT_PROFILE);
const HOURS = [5, 8, 6, 4, 10, 14, 9, 6, 8, 12, 16, 22, 20, 28, 34, 40, 44, 18]; // 6am..11pm, synced (simulated)

const fresh = () => ({
  screen: "splash", dir: 1, hist: JSON.parse(JSON.stringify(window.MP_HISTORY || [])),
  mood: null, tags: [], stMode: "sync", man: { study: 125, social: 125, video: 70, games: 30 },
  now: 20 * 60 + 40, weekday: 2, date: "Tuesday 8 December",
  result: null, skipped: {}, startedBreak: null, ticks: {}, secs: 20 * 60, timer: null,
  sun: 340, streak: 6, gearOn: ["scarf"],
  jText: "", jColor: 4, jSticker: "🌸", promptIx: 0,
  journal: [
    { d: "Mon 7 Dec", t: "Finished the methodology bit of my IA. Dad made chai without me asking.", c: 4, s: "☕" },
    { d: "Sun 6 Dec", t: "Volleyball for an hour and I didn't check my phone once.", c: 5, s: "🏐" },
    { d: "Sat 5 Dec", t: "Good feedback on my Econ draft. Sunset from the terrace.", c: 3, s: "🌅" }
  ],
  habits: [
    { id: "checkin", name: "Evening check-in", emo: "🌙", bg: "var(--lav)", week: [1, 1, 1, 1, 1, 1, 0], streak: 6, goal: 7 },
    { id: "charger", name: "Charger outside my room", emo: "🔌", bg: "var(--sky)", week: [1, 0, 1, 1, 0, 1, 0], streak: 1, goal: 5 },
    { id: "walk", name: "10-min walk, no phone", emo: "🚶", bg: "var(--mint)", week: [1, 1, 0, 1, 1, 0, 0], streak: 0, goal: 5 },
    { id: "good", name: "One good thing", emo: "🌸", bg: "var(--peach)", week: [1, 1, 1, 0, 1, 1, 0], streak: 2, goal: 7 }
  ],
  tip: 0, sheet: null, banner: null, toast: null, set: { read: true, pause: true, share: false, nudges: true },
  safety: false
});
let S = fresh();

const level = () => { let l = 0; LEVELS.forEach(([, v], i) => { if (S.sun >= v) l = i; }); return l; };
const totalScreen = () => S.stMode === "sync" ? 350 : Object.values(S.man).reduce((a, b) => a + b, 0);
const social = () => S.stMode === "sync" ? 125 : S.man.social;
const moodInt = () => S.mood == null ? 3 : Math.round(S.mood);
const patch = (o) => window.patchSVG(Object.assign({ level: level(), gear: S.gearOn }, o));

function makePlan() {
  const hist = S.safety ? S.hist.slice(0, -2).concat([{ mood: 2, screen: 300 }, { mood: 1, screen: 320 }]) : S.hist;
  S.result = AI.buildPlan({ mood: S.mood, screen: totalScreen(), social: social(), now: S.now, weekday: S.weekday, deadlineDays: 3 }, PROFILE, hist);
}

/* ---------- screens ---------- */
const nav = (on) => `<nav class="nav" aria-label="Main">${[["home", "home", "Today"], ["plan", "plan", "Plan"], ["journal", "book", "Journal"], ["habits", "sprout", "Habits"], ["you", "user", "You"]]
  .map(([s, i, l]) => `<button data-go="${s}" class="${on === s ? "on" : ""}" aria-label="${l}">${ic(i)}<span>${l}</span></button>`).join("")}</nav>`;
const top = (title, sub, back = "home", right = "") => `<div class="topbar"><button class="iconbtn" data-back="${back}" aria-label="Back">${ic("back")}</button><div class="t">${sub ? `<div class="kick">${sub}</div>` : ""}<div class="h2">${title}</div></div>${right}</div>`;

const V = {};
V.splash = () => `<div class="view nonav" style="background:linear-gradient(180deg,#E9E2FF 0,#FFF8EE 70%);display:flex;flex-direction:column;justify-content:space-between;padding-top:110px">
  <div style="text-align:center"><div class="patch-wrap bob">${patch({ mood: 4.8, size: 190, level: 3, gear: [] })}</div>
  <div class="h1 mt20" style="font-size:40px">MindPatch</div><p class="muted mt8" style="font-size:17px;font-weight:700">Small breaks. Kinder evenings.<br>A calmer way to live with your phone.</p></div>
  <div class="stack"><div class="speech" style="align-self:center">Hi, I'm Patch. I grow when you look after yourself.</div>
  <button class="btn mt12" data-go="lock">Start the demo</button><p class="small muted" style="text-align:center">Prototype · Aanya's phone · Tue 8 Dec · data is simulated</p></div></div>`;

V.lock = () => {
  const n1 = AI.liveNudge("checkin", 20 * 60 + 30, PROFILE, 1), n2 = AI.liveNudge("long", 16 * 60 + 30, PROFILE, 0);
  const app = `<div class="app">${window.patchSVG({ mood: 4.2, size: 40, level: 2 })}</div>`;
  return `<div class="lock"><div class="date">${S.date}</div><div class="clock">8:30</div>
  <div style="flex:1"></div>
  <div class="stack" style="gap:10px">
   <button class="notif" data-go="mood">${app}<div style="flex:1"><div class="row between"><span class="t">MindPatch</span><span class="small muted">now</span></div><div class="b">${n1.text}</div><div class="acts2"><span>Check in</span><span>Not now</span></div></div></button>
   <button class="notif" data-go="break-quick">${app}<div style="flex:1"><div class="row between"><span class="t">MindPatch</span><span class="small muted">4:30 pm</span></div><div class="b">${n2.text}</div></div></button>
  </div><p style="text-align:center;font-weight:800;font-size:13px;margin-top:18px;opacity:.85">Tap a notification</p></div>`;
};

V.home = () => {
  const r = S.result, m = S.mood;
  const next = r && r.plan.find(i => !S.skipped[i.id]);
  const lv = level();
  const hero = r ? `<div class="kick" style="color:var(--green-d)">Checked in ✓</div><div class="h2 mt8">Your plan is ready</div><p class="small muted mt8">${next ? `Next: ${next.title.toLowerCase()}${next.time != null ? " at " + fmt(next.time) : ""}.` : "All done for tonight."}</p><button class="btn sm mt12" data-go="plan">See tonight's plan</button>`
    : `<div class="h2">How's your evening going?</div><p class="small muted mt8">Two quick taps and Patch makes you a small plan for tonight.</p><button class="btn sm mt12" data-go="mood">Check in · 10 s</button>`;
  return `<div class="view">
  <div class="row between"><div><div class="kick">${S.date}</div><div class="h1 mt8">Good evening, Aanya</div></div><button class="iconbtn" data-go="you" aria-label="You">${ic("user")}</button></div>
  <div class="card tint-lav mt16" style="display:flex;gap:6px;align-items:center;padding:14px 12px 14px 16px">
   <div style="flex:1">${hero}</div><div class="bob">${patch({ mood: m == null ? 4 : m, size: 108 })}</div></div>
  <div class="row mt12" style="gap:10px">
   <div class="card" style="flex:1;padding:12px;text-align:center"><div style="font-size:22px">🔥</div><b class="h3">${S.streak} days</b><div class="small muted">check-in streak</div></div>
   <div class="card" style="flex:1;padding:12px;text-align:center"><div style="font-size:22px">☀️</div><b class="h3">${S.sun}</b><div class="small muted">sunshine</div></div>
   <div class="card" style="flex:1;padding:12px;text-align:center" data-go="habits" role="button"><div style="font-size:22px">🌱</div><b class="h3">${LEVELS[lv][0]}</b><div class="small muted">Patch's level</div></div>
  </div>
  <button class="card mt12" data-go="screen" style="display:block;width:100%;text-align:left"><div class="row between"><div><div class="kick">Screen time today</div><div class="h2 mt8">${hm(totalScreen())}</div></div>${ring(totalScreen(), 60)}</div><div class="small muted mt8">Synced 8:38 pm · your goal is 4h 00m</div></button>
  <button class="card tint-butter mt12 row" data-go="tips" style="width:100%;text-align:left"><div style="font-size:30px">💡</div><div style="flex:1"><div class="kick" style="color:var(--gold)">Tip of the day</div><div class="h3 mt8">${TIPS[0].title}</div></div>${ic("next")}</button>
  <button class="card tint-peach mt12 row" data-go="journal" style="width:100%;text-align:left"><div style="font-size:30px">🌸</div><div style="flex:1"><div class="kick orange" style="color:var(--orange-d)">Gratitude</div><div class="h3 mt8">One good thing from today?</div></div>${ic("next")}</button>
  </div>${nav("home")}`;
};

function ring(min, size, goal = 240) {
  const r = size / 2 - 7, c = 2 * Math.PI * r, f = Math.min(1, min / 480);
  const over = min > goal, col = over ? "#F2A27C" : "#1E9E66";
  return `<div class="ring" style="width:${size}px;height:${size}px"><svg width="${size}" height="${size}"><circle cx="${size / 2}" cy="${size / 2}" r="${r}" fill="none" stroke="#F1E8DA" stroke-width="10"/>
  <circle cx="${size / 2}" cy="${size / 2}" r="${r}" fill="none" stroke="#6C4CF1" stroke-width="10" stroke-linecap="round" stroke-dasharray="${c * Math.min(f, goal / 480)} ${c}"/>
  ${over ? `<circle cx="${size / 2}" cy="${size / 2}" r="${r}" fill="none" stroke="${col}" stroke-width="10" stroke-linecap="round" stroke-dasharray="0 ${c * goal / 480} ${c * (f - goal / 480)} ${c}"/>` : ""}</svg></div>`;
}

V.mood = () => {
  const m = S.mood == null ? 3 : S.mood, mi = Math.round(m), set = S.mood != null;
  const tags = ["Tired", "Stressed", "Exams", "Lonely", "Bored", "Anxious", "Calm", "Proud", "Happy"];
  return `<div class="view nonav">
  ${top("How are you feeling?", "Step 1 of 2")}
  <div class="progress"><i style="width:50%"></i></div>
  <div class="moodface mt16" id="mface" style="background:${set ? MOODTINT[mi] : "#F6EEE2"}"><div class="bob" id="mpatch">${patch({ mood: m, size: 160 })}</div></div>
  <div style="text-align:center" class="mt12"><div class="h2" id="mword">${set ? MOODWORD[mi] : "Slide to pick"}</div><div class="small muted" id="mhint">${set ? "No wrong answer. Patch just listens." : "Patch copies your face. Drag the dot."}</div></div>
  <div class="slider"><div class="track"></div><div class="knob" id="knob" style="left:${(m - 1) / 4 * 100}%;border-color:${set ? "var(--ink)" : "#B8AFC9"}"></div>
   <input type="range" id="mslider" min="1" max="5" step="0.01" value="${m}" aria-label="Mood from 1 really low to 5 great" aria-valuetext="${set ? MOODWORD[mi] : "not set"}"></div>
  <div class="scale"><span>Really low</span><span>Okay</span><span>Great</span></div>
  <div class="h3 mt20">What's going on? <span class="small muted" style="font-weight:600">optional</span></div>
  <div class="tags mt12">${tags.map(t => `<button class="chip ${S.tags.includes(t) ? "on" : ""}" data-tag="${t}" aria-pressed="${S.tags.includes(t)}">${t}</button>`).join("")}</div>
  <div class="row mt16 small muted" style="gap:8px">${ic("lock")} Your mood stays on this phone.</div>
  <button class="btn mt16" data-go="screen" ${set ? "" : "disabled"} id="mnext">Next</button>
  </div>`;
};

V.screen = () => {
  const tot = totalScreen(), goal = PROFILE.screenGoal, over = tot - goal;
  const cats = [["📚", "Study and school", S.stMode === "sync" ? 125 : S.man.study, "#7FDDB0"], ["💬", "Social media", social(), "#B39CFF"], ["▶️", "Video", S.stMode === "sync" ? 70 : S.man.video, "#8FA5F5"], ["🎮", "Games", S.stMode === "sync" ? 30 : S.man.games, "#FFC2A1"]];
  const fromCheckin = S.mood != null;
  const body = S.stMode === "sync" ? `
   <div class="card mt12 row" style="gap:16px">${ringBig(tot)}<div><span class="pill ${over > 0 ? "warn" : ""}" style="background:${over > 0 ? "var(--peach)" : "var(--mint)"};color:${over > 0 ? "var(--orange-d)" : "var(--green-d)"}">${over > 0 ? hm(over) + " over goal" : "Under your goal"}</span>
    <p class="small muted mt8">${over > 0 ? "No stress. Long study days happen. Let's plan a couple of breaks." : "Nice balance today."}</p></div></div>
   <div class="card mt12"><div class="row between"><div class="h3">When you used it</div><span class="small muted">most at night</span></div>
    <div class="bars mt12">${HOURS.map((v, i) => `<i class="${v >= 28 ? "hi" : ""}" style="height:${v / 44 * 100}%"></i>`).join("")}</div>
    <div class="row between small muted mt8"><span>6 am</span><span>12 pm</span><span>6 pm</span><span>11 pm</span></div></div>
   <div class="card mt12 stack"><div class="h3">By type</div>${cats.map(([e, n, v, c]) => `<div class="cat"><span>${e}</span><span>${n}</span><span>${hm(v)}</span><div class="bar"><i style="width:${v / 180 * 100}%;background:${c}"></i></div></div>`).join("")}
    <div class="small muted">Social budget: ${PROFILE.socialGoal} min a day (you chose this)</div></div>
   <div class="row small muted mt12" style="gap:8px">${ic("phone")} Synced from Digital Wellbeing at 8:38 pm (simulated)</div>`
    : `<div class="card mt12"><p class="small muted">No sync on your phone? Add rough numbers. Close enough is fine.</p>
    ${cats.map(([e, n, v], i) => { const k = ["study", "social", "video", "games"][i]; return `<div class="stepper"><span class="row" style="font-weight:800">${e} ${n}</span><div class="ctl"><button data-man="${k}" data-d="-15" aria-label="Less ${n}">−</button><span class="val">${hm(v)}</span><button data-man="${k}" data-d="15" aria-label="More ${n}">+</button></div></div>`; }).join("")}
    <div class="row between mt12"><span class="h3">Total</span><span class="h2">${hm(tot)}</span></div></div>`;
  return `<div class="view nonav">${top("Today's screen time", fromCheckin ? "Step 2 of 2" : "Dashboard", fromCheckin ? "mood" : "home")}
  ${fromCheckin ? `<div class="progress"><i style="width:100%"></i></div>` : ""}
  <div class="seg mt16" role="tablist"><button class="${S.stMode === "sync" ? "on" : ""}" data-st="sync" role="tab">Synced</button><button class="${S.stMode === "man" ? "on" : ""}" data-st="man" role="tab">Enter manually</button></div>
  ${body}
  <button class="btn mt16" data-act="plan" ${fromCheckin ? "" : "disabled"}>${ic("spark")} ${fromCheckin ? "Make my plan" : "Check in first to plan"}</button>
  ${fromCheckin ? "" : `<button class="btn ghost" data-go="mood">Check in now</button>`}</div>`;
};
function ringBig(tot) {
  return `<div class="ring">${ring(tot, 150).replace('<div class="ring" style="width:150px;height:150px">', "").replace(/<\/div>$/, "")}<div class="mid"><div><div class="big">${hm(tot).replace(" ", "<br>")}</div><div class="small muted" style="font-size:12px">goal 4h</div></div></div></div>`;
}

const KINDSTYLE = { support: "tint-rose", break: "tint-lav", focus: "tint-sky", journal: "tint-peach", social: "tint-butter", wind: "" };
V.plan = () => {
  const r = S.result;
  if (!r) return `<div class="view">${top("Tonight's plan", "AI planner")}<div style="text-align:center;margin-top:40px">${patch({ mood: 3.4, size: 150 })}<div class="h2 mt16">Check in first</div><p class="muted mt8">Patch plans from your mood and today's screen time. It takes 10 seconds.</p><button class="btn mt20" data-go="mood">Check in</button></div></div>${nav("plan")}`;
  const L = r.learned;
  return `<div class="view">${top("Tonight's plan", "AI planner", "home", `<button class="iconbtn" data-go="learn" aria-label="What Patch learned">${ic("chart")}</button>`)}
  <div class="card tint-mint why"><div style="flex:none;margin-top:-4px">${patch({ mood: S.mood, size: 64 })}</div><div style="flex:1"><div class="kick" style="color:var(--green-d)">${ic("spark")} Why this plan?</div>${V11 && r.reasons.length ? `<ul class="whylist">${r.reasons.map(x => `<li><b>${x.id}</b><span>${x.text[0].toUpperCase() + x.text.slice(1)}</span></li>`).join("")}</ul>` : `<p class="small mt8" style="font-weight:600">${r.why}</p>`}${r.tough ? `<p class="small mt8" style="font-weight:700">Today is usually harder for you, so the break is a bit longer.</p>` : ""}</div></div>
  ${L.on ? `<button class="row small mt12 learnlink" data-go="learn" style="gap:8px;font-weight:800;color:var(--purple)">${ic("chart")} Learning on · ${L.days} days of your patterns ${ic("next")}</button>` : `<p class="small muted mt12">Patch starts learning your patterns after 5 days.</p>`}
  <div class="timeline mt16">${r.plan.map(it => item(it)).join("")}</div>
  ${r.dropped.length ? `<p class="small muted mt16">Patch keeps plans to 3 things, so it left out ${r.dropped.length} smaller one${r.dropped.length > 1 ? "s" : ""}.</p>` : ""}
  <p class="small muted mt12">Every item can be skipped. Nothing is counted against you.</p>
  </div>${nav("plan")}`;
};
function item(it) {
  const sk = S.skipped[it.id], done = S.skipped[it.id] === "done";
  const time = it.time != null ? `<span class="pill" style="background:#fff">${ic("timer")} ${fmt(it.time)}${it.mins ? " · " + it.mins + " min" : ""}</span>` : (it.mins ? `<span class="pill" style="background:#fff">${it.mins} min</span>` : "");
  let acts = "";
  if (it.acts && it.acts.length) acts = `<div class="acts">${it.acts.map(a => `<div class="act"><span class="em">${AI.ACTS[a].icon}</span>${AI.ACTS[a].label}</div>`).join("")}${it.fresh ? `<div class="act new"><span class="em">${AI.ACTS[it.fresh].icon}</span>${AI.ACTS[it.fresh].label}<span class="pill" style="background:var(--lav);color:var(--purple-d);margin-left:auto">New idea</span></div>` : ""}</div>`;
  const btns = {
    break: `<button class="btn sm" data-act="startbreak" data-id="${it.id}">Start break</button>`,
    focus: `<button class="btn sm" data-act="focus" data-id="${it.id}">Start focus</button>`,
    journal: `<button class="btn sm" data-go="journal">Write now</button>`,
    support: `<button class="btn sm" data-act="call">${ic("call")} Call 14416</button><button class="btn sm white" data-act="friend">Text a friend</button>`,
    social: `<button class="btn sm" data-act="okay" data-id="${it.id}">Sounds good</button>`,
    wind: `<button class="btn sm" data-act="okay" data-id="${it.id}">Remind me</button>`
  }[it.kind];
  return `<div class="titem ${it.kind}" style="${sk ? "opacity:.55" : ""}"><div class="card ${KINDSTYLE[it.kind]}"><div class="row between"><span class="kick">${it.id} · ${{ support: "Support", break: "Break", focus: "Focus", journal: "Gratitude", social: "Social budget", wind: "Wind-down" }[it.kind]}</span>${time}</div>
   <div class="h3 mt8">${it.title}</div><p class="small muted mt8">${it.detail}</p>${acts}
   ${sk ? `<p class="small mt12" style="font-weight:800">${done ? "✅ Done" : "Skipped for tonight. That's fine."}</p>${V12 ? `<button class="undo" data-act="undo" data-id="${it.id}">${done ? "Undo" : "Bring it back"}</button>` : ""}` : `<div class="row mt12" style="flex-wrap:wrap;gap:8px">${btns}${it.kind !== "support" ? `<button class="btn sm white" data-act="skip" data-id="${it.id}">Not now</button>` : ""}</div>`}</div></div>`;
}

V.break = () => {
  const it = S.startedBreak || { acts: ["stretch", "water", "breathe"], fresh: null, mins: 5, title: "5-min breathing break" };
  const acts = it.acts.concat(it.fresh ? [it.fresh] : []);
  const mm = Math.floor(S.secs / 60), ss = String(S.secs % 60).padStart(2, "0");
  const any = acts.some(a => S.ticks[a]);
  return `<div class="view nonav" style="background:linear-gradient(180deg,#EFE9FF 0,#FFF8EE 60%)">${top(it.title, "Break · phone face-down", S.result ? "plan" : "home")}
  <div class="breath"><div class="c1"></div><div class="c2"></div><div class="txt"><div class="time" id="btime">${mm}:${ss}</div><div class="small muted" id="bcue" style="font-weight:800">Breathe in…</div></div></div>
  <p class="small muted" style="text-align:center;margin-top:6px">Follow the circle. The phone buzzes once when the break ends.</p>
  <div class="card mt16 stack" style="gap:6px"><div class="h3">Tick what you did</div>
  ${acts.map(a => `<button class="row" data-tick="${a}" style="min-height:48px;text-align:left"><span class="check ${S.ticks[a] ? "on" : ""}">${S.ticks[a] ? ic("check") : ""}</span><span style="font-size:20px">${AI.ACTS[a].icon}</span><span style="font-weight:700;flex:1">${AI.ACTS[a].label}</span>${a === it.fresh ? `<span class="pill" style="background:var(--lav);color:var(--purple-d)">New</span>` : ""}</button>`).join("")}
  <p class="small muted">Ticks teach Patch which ideas you like.</p></div>
  <button class="btn green mt16" data-act="donebreak">${any ? "I'm back · collect sunshine" : "End break"}</button>
  <button class="btn ghost" data-act="skiptime">Skip the timer (demo only)</button></div>`;
};

V.reward = () => {
  const lv = level(), nextLv = LEVELS[lv + 1];
  const unlocked = S.justUnlocked;
  return `<div class="view nonav reward" style="text-align:center;padding-top:80px">
  <div class="kick" style="color:var(--gold)">Break done</div><div class="h1 mt8">Nice one, Aanya!</div>
  <div class="bob mt16" style="display:inline-block">${patch({ mood: 5, size: 180 })}</div>
  <div class="xp mt16"><div class="card"><b>+${S.lastGain || 30}</b><span class="small muted">sunshine ☀️</span></div><div class="card"><b>${S.streak}</b><span class="small muted">day streak 🔥</span></div><div class="card"><b>${LEVELS[lv][0]}</b><span class="small muted">Patch's level 🌱</span></div></div>
  ${nextLv ? `<div class="card mt12" style="text-align:left"><div class="row between small" style="font-weight:800"><span>Next: ${nextLv[0]}</span><span>${S.sun} / ${nextLv[1]}</span></div><div class="progress mt8"><i style="width:${Math.min(100, (S.sun - LEVELS[lv][1]) / (nextLv[1] - LEVELS[lv][1]) * 100)}%"></i></div></div>` : ""}
  ${unlocked ? `<div class="card tint-lav mt12 row" style="text-align:left"><div style="font-size:30px">🎧</div><div><div class="h3">New for Patch: ${unlocked}</div><p class="small muted">Put it on in Habits.</p></div></div>` : ""}
  <p class="small muted mt16">Sunshine only goes up. Missing a day never takes it away.</p>
  <button class="btn mt16" data-go="${S.result ? "plan" : "home"}">Back to ${S.result ? "my plan" : "today"}</button></div>`;
};

const PROMPTS = ["What made you smile today?", "Who helped you today, even a little?", "What's one thing you did well?", "Something small you're looking forward to?", "What felt calm today?"];
V.journal = () => {
  const todayC = S.journal[0] && S.journal[0].d === "Today" ? MOODCOL[S.journal[0].c] : (S.mood != null ? MOODCOL[Math.round(S.mood)] : null);
  const cal = Array.from({ length: 14 }, (_, i) => i < 8 ? MOODCOL[(window.MP_HISTORY[i] || {}).mood] : i === 8 ? todayC : null);
  return `<div class="view"><div class="row between"><div><div class="kick">Gratitude journal</div><div class="h1 mt8">Good things</div></div><span class="pill" style="background:var(--mint);color:var(--green-d)">${ic("lock")} Private</span></div>
  <div class="card tint-peach mt16"><div class="row between"><span class="kick orange" style="color:var(--orange-d)">Tonight's prompt</span><button class="iconbtn" data-act="prompt" aria-label="Another prompt">${ic("shuffle")}</button></div><div class="h2 mt8">${PROMPTS[S.promptIx]}</div></div>
  <div class="paper mt12"><textarea id="jtext" placeholder="Write a line or two…" aria-label="Journal entry">${S.jText}</textarea></div>
  <div class="row between mt12"><div class="swatches" role="radiogroup" aria-label="Colour">${[1, 2, 3, 4, 5].map(c => `<button data-jc="${c}" class="${S.jColor === c ? "on" : ""}" style="background:${MOODCOL[c]}" aria-label="Colour ${MOODWORD[c]}"></button>`).join("")}</div></div>
  <div class="row mt12" style="gap:6px;flex-wrap:wrap">${["🌸", "☕", "📚", "🏐", "🌙", "⭐", "🎶", "🐶"].map(s => `<button class="chip ${S.jSticker === s ? "on" : ""}" data-js="${s}" style="min-width:44px;justify-content:center;font-size:18px" aria-label="Sticker ${s}">${s}</button>`).join("")}</div>
  <button class="btn mt16" data-act="savej">Save it</button>
  <div class="card mt16"><div class="row between"><div class="h3">Last two weeks</div><span class="small muted">colour = mood</span></div>
   <div class="cal mt12">${["M", "T", "W", "T", "F", "S", "S"].map(d => `<span>${d}</span>`).join("")}${cal.map((c, i) => `<i style="${c ? "background:" + c : ""}${i === 8 ? ";box-shadow:0 0 0 3px var(--purple)" : ""}"></i>`).join("")}</div></div>
  <div class="stack mt16">${S.journal.map(e => `<div class="entry" style="--c:${MOODCOL[e.c]}"><span class="sticker">${e.s}</span><div class="small muted" style="font-weight:800">${e.d}</div><p class="mt8" style="font-weight:600;padding-right:28px">${e.t}</p></div>`).join("")}</div>
  </div>${nav("journal")}`;
};

const BADGES = [["🌙", "Night owl tamed", "Charger outside 3 nights", 1, "var(--lav)"], ["🔥", "Week of check-ins", "7 days in a row", 0, "var(--peach)"], ["🚶", "Walk it off", "5 phone-free walks", 1, "var(--mint)"], ["🌸", "Kind words", "7 good things", 1, "var(--rose)"], ["🎯", "Focus five", "5 focus blocks", 0, "var(--sky)"], ["🫧", "Calm breather", "Breathing break x3", 0, "var(--butter)"]];
V.habits = () => {
  const lv = level(), nextLv = LEVELS[lv + 1];
  const owned = Object.entries(GEAR_AT).filter(([l]) => lv >= +l).map(([, g]) => g);
  return `<div class="view"><div class="kick">Habit tracker</div><div class="h1 mt8">Patch's garden</div>
  <div class="card tint-mint mt16 row" style="gap:6px"><div class="bob">${patch({ mood: 4.6, size: 110 })}</div><div style="flex:1"><div class="h2">${LEVELS[lv][0]}</div><p class="small muted">Level ${lv + 1} of 5 · ${S.sun} ☀️</p>
   ${nextLv ? `<div class="progress mt8"><i style="width:${(S.sun - LEVELS[lv][1]) / (nextLv[1] - LEVELS[lv][1]) * 100}%"></i></div><p class="small mt8" style="font-weight:800">${nextLv[1] - S.sun} ☀️ to ${nextLv[0]}</p>` : ""}
   ${owned.length ? `<div class="row mt8" style="gap:6px;flex-wrap:wrap">${owned.map(g => `<button class="chip gearchip ${S.gearOn.includes(g) ? "on" : ""}" data-gear="${g}" style="min-height:34px;font-size:12.5px">${{ scarf: "🧣 Scarf", headphones: "🎧 Headphones", beanie: "🧢 Beanie" }[g]}</button>`).join("")}</div>` : ""}</div></div>
  <div class="row between mt20"><div class="h2">This week</div><button class="btn sm white" data-act="addhabit">${ic("plus")} Add</button></div>
  <div class="stack mt12">${S.habits.map(h => { const done = h.week[6]; return `<div class="card habit"><div class="emo" style="background:${h.bg}">${h.emo}</div><div class="info"><div style="font-weight:800">${h.name}</div><div class="small muted">${h.streak ? `🔥 ${h.streak} day${h.streak > 1 ? "s" : ""}` : "Start today"} · goal ${h.goal}/week</div><div class="week">${h.week.map((d, i) => `<i class="${d ? (i === 6 ? "t" : "d") : ""}"></i>`).join("")}</div></div>
   <button class="tick ${done ? "on" : ""}" data-habit="${h.id}" aria-pressed="${!!done}" aria-label="Mark ${h.name} done today">${done ? ic("check") : ""}</button></div>`; }).join("")}</div>
  <p class="small muted mt12">Missed a day? Streaks take a nap, they don't reset. One rest day a week is built in.</p>
  <div class="h2 mt20">Badges</div>
  <div class="badges mt12">${BADGES.map(([e, n, d, got, bg]) => `<div class="badge ${got ? "" : "locked"}"><div class="b" style="background:${bg}">${e}</div>${n}<div class="small muted" style="font-weight:600;font-size:11px;margin-top:3px">${got ? "Earned" : d}</div></div>`).join("")}</div>
  </div>${nav("habits")}`;
};

const TIPS = [
  { title: "Try the 20-20-20 rule", body: "Every 20 minutes of screen, look at something 20 feet away for 20 seconds. Your eyes get a reset without leaving your desk.", why: "Recommended by eye-care bodies for screen strain (Johnson & Rosenfield, 2023, looked at the evidence behind it).", bg: "#DDF0FF", e: "👀" },
  { title: "Charge it outside your room", body: "Phone use around bedtime hurts sleep more than total screen time does. If the phone sleeps somewhere else, so do you.", why: "Scottish Government review on screen use and sleep.", bg: "#E9E2FF", e: "🔌" },
  { title: "Pause before you open", body: "Before Instagram opens, Patch waits 5 seconds and asks if you still want it. You always can. Often you won't.", why: "Grüning et al. (2023, PNAS): a short pause with an easy way out cut app openings.", bg: "#FFF3C4", e: "⏸️" },
  { title: "Box breathing", body: "In for 4, hold for 4, out for 4, hold for 4. Four rounds take about a minute and calm your body down.", why: "Short guided breaks reduced stress in a Headspace trial with students (Yang et al., 2018).", bg: "#DDF6EA", e: "🫧" },
  { title: "Small limits beat big detoxes", body: "30 minutes of social media a day is enough to feel better. You don't need to quit.", why: "Hunt et al. (2018): limiting social apps to 10 min each cut loneliness and low mood in 3 weeks.", bg: "#FFE6D6", e: "🎯" }
];
V.tips = () => {
  const t = TIPS[S.tip];
  return `<div class="view nonav">${top("Daily wellness tips", "Tip " + (S.tip + 1) + " of " + TIPS.length)}
  <div class="tipcard mt12" style="background:${t.bg}"><div><div style="font-size:54px">${t.e}</div><div class="h1 mt12" style="font-size:28px">${t.title}</div><p class="mt12" style="font-size:16.5px;line-height:1.5;font-weight:600">${t.body}</p></div>
  <p class="small mt16" style="color:var(--ink2)"><b>Why it works:</b> ${t.why}</p></div>
  <div class="dots mt16">${TIPS.map((_, i) => `<i class="${i === S.tip ? "on" : ""}"></i>`).join("")}</div>
  <div class="row mt16" style="gap:10px"><button class="btn white" data-act="tipprev" ${S.tip === 0 ? "disabled" : ""} ${V12 ? 'aria-label="Previous tip"' : ""}>${ic("back")}</button><button class="btn" data-act="tipnext">${S.tip === TIPS.length - 1 ? "Done" : "Next tip"}</button></div>
  <button class="btn ghost mt8" data-act="tiphabit">${ic("plus")} Turn this into a habit</button></div>`;
};

V.learn = () => {
  const hist = S.hist, L = AI.learn(hist);
  const sc = L.order.slice(0, 5).map(k => [k, L.scores[k], L.tally[k]]);
  const days = hist.map(d => d);
  return `<div class="view nonav">${top("What Patch learned", `From ${L.days} days of your check-ins`, S.result ? "plan" : "you")}
  <div class="card tint-lav row"><div>${patch({ mood: 4.2, size: 70, gear: ["glasses"] })}</div><p class="small" style="font-weight:700">Patch only learns from what you do in this app. It never reads your messages or what you watch.</p></div>
  <div class="h3 mt20">Your last ${days.length} days</div>
  <div class="card mt12"><div class="mini">${days.map(d => `<div class="col"><span style="width:16px;height:16px;border-radius:50%;background:${MOODCOL[d.mood]};border:2px solid #fff;box-shadow:0 0 0 1px #E3D8C7"></span><i style="height:${d.screen / 400 * 80}px;background:${d.screen > 240 ? "#C9BBFF" : "#9FE2C2"}"></i>${"SMTWTFS"[d.weekday]}</div>`).join("")}</div>
  <div class="row small muted mt8" style="gap:12px;flex-wrap:wrap"><span>● mood</span><span class="legend-over" style="color:#8C78E8">▮ over 4h</span><span class="legend-under" style="color:var(--green)">▮ under 4h</span></div></div>
  <div class="stack mt16">${L.notes.map((n, i) => `<div class="card learned"><div class="n" style="background:${["var(--mint)", "var(--peach)", "var(--sky)", "var(--butter)"][i % 4]}">${["🏅", "⏰", "🔔", "📅"][i % 4]}</div><p class="small" style="font-weight:700">${n}</p></div>`).join("")}</div>
  <div class="card mt16"><div class="h3">Break ideas, ranked by what you do</div><div class="stack mt12" style="gap:10px">${sc.map(([k, s, t]) => `<div><div class="row between small" style="font-weight:800"><span>${AI.ACTS[k].icon} ${AI.ACTS[k].label}</span><span class="muted">done ${t.done} of ${t.shown}</span></div><div class="progress mt8"><i style="width:${s * 100}%;background:var(--purple)"></i></div></div>`).join("")}</div>
  <p class="small muted mt12">Ideas start with a fair guess, so one skip doesn't bury them. Untried ideas still get a turn as a "New idea".</p></div>
  ${L.insight ? `<div class="card tint-butter mt16"><div class="h3">A pattern in your log</div><p class="small mt8" style="font-weight:600">Average mood was <b>${L.insight.light}</b> on days under 4 hours and <b>${L.insight.heavy}</b> on days over. That's ${L.insight.nLight} and ${L.insight.nHeavy} days, so treat it as a hint, not proof.</p></div>` : ""}
  <button class="btn white mt16" data-act="resetlearn">Reset what Patch learned</button></div>`;
};

V.you = () => `<div class="view"><div class="row" style="gap:14px"><div style="width:64px;height:64px;border-radius:22px;background:var(--peach);display:grid;place-items:center;font-family:var(--head);font-weight:700;font-size:28px;color:var(--orange-d)">A</div><div><div class="h1">Aanya</div><div class="small muted">Class 12 · Ahmedabad</div></div></div>
  ${V11 ? "" : `<button class="card tint-rose mt16 row" data-act="call" style="width:100%;text-align:left"><div style="font-size:28px">💗</div><div style="flex:1"><div class="h3">Need to talk to someone?</div><div class="small muted">Tele MANAS · free, 24/7 · MindPatch isn't therapy</div></div><span class="btn sm" style="pointer-events:none">${ic("call")} 14416</span></button>`}<div class="card tint-rose mt16" style="${V11 ? "" : "display:none"}"><div class="row"><div style="font-size:28px">💗</div><div><div class="h3">Need to talk to someone?</div><div class="small muted">Tele MANAS · free, any time. MindPatch isn't therapy.</div></div></div><button class="btn sm mt12" data-act="call" style="width:100%">${ic("call")} Call 14416</button></div>
  <div class="kick mt20">Your routine</div>
  <div class="list mt8">${[["🌙", "Bedtime", fmt(PROFILE.bedtime)], ["📚", "Study block", "6 to 9 pm"], ["📱", "Screen goal", "4h a day"], ["💬", "Social budget", "60 min a day"], ["🔕", "Quiet hours", "11 pm to 7 am"], ["🔔", "Notifications", "max 3 a day"]].map(([e, n, v]) => `<div class="li"><span>${e}</span>${n}<span class="v">${v}</span></div>`).join("")}</div>
  <div class="kick mt20">Your data · stays on this phone</div>
  <div class="list mt8">${[["read", "Read screen time", "totals by app type only"], ["pause", "Pause before social apps", "Instagram, YouTube"], ["nudges", "Gentle notifications", "you can switch off any time"], ["share", "Share a weekly summary", "off · you choose who"]].map(([k, n, d]) => `<button class="li" data-sw="${k}" style="width:100%;text-align:left" role="switch" aria-checked="${S.set[k]}"><div><div>${n}</div><div class="small muted" style="font-weight:600">${d}</div></div><span class="switch ${S.set[k] ? "on" : ""}"></span></button>`).join("")}</div>
  <div class="list mt16"><button class="li" data-go="learn" style="width:100%">${ic("chart")} What Patch learned<span class="v">${ic("next")}</span></button><button class="li" data-go="tips" style="width:100%">${ic("bulb")} Wellness tips<span class="v">${ic("next")}</span></button><button class="li" data-go="screen" style="width:100%">${ic("phone")} Screen-time dashboard<span class="v">${ic("next")}</span></button></div>
  <p class="small muted mt16" style="text-align:center">MindPatch prototype · made by Nikhil Raimalani</p></div>${nav("you")}`;

/* ---------- render + events ---------- */
function render(anim = true) {
  const host = $("#app");
  const name = S.screen === "break-quick" ? "break" : S.screen;
  const statusLight = name === "lock", clear = !V11 || ["lock", "splash", "break", "reward", "mood"].includes(name);
  host.innerHTML = `<div class="status ${statusLight ? "light" : ""} ${clear ? "" : "solid"}"><span>${name === "lock" ? "" : fmt(S.now).replace(" pm", "")}</span><span class="icons">${sig()}</span></div>` + V[name]() +
    (S.banner ? `<button class="banner notif" data-act="banner">${`<div class="app">${window.patchSVG({ mood: 4.2, size: 40, level: 2 })}</div>`}<div style="flex:1"><div class="row between"><span class="t">MindPatch</span><span class="small muted">now</span></div><div class="b">${S.banner.text}</div><div class="acts2"><span>${S.banner.cta || "Start"}</span><span>Not now</span></div></div></button>` : "") +
    (S.toast ? `<div class="toast" role="status">${S.toast}</div>` : "") + (S.sheet ? sheet() : "");
  const v = host.querySelector(".view");
  if (v && anim) v.classList.add(S.dir > 0 ? "enter" : "enter-back");
  if (name === "mood") bindMood();
  if (name === "journal") { const t = $("#jtext"); t.addEventListener("input", e => S.jText = e.target.value); }
  side();
}
const sig = () => `<svg width="18" height="12" viewBox="0 0 18 12" fill="currentColor"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5" width="3" height="7" rx="1"/><rect x="10" y="2" width="3" height="10" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg><svg width="26" height="12" viewBox="0 0 26 12"><rect x=".5" y=".5" width="22" height="11" rx="3" fill="none" stroke="currentColor" opacity=".5"/><rect x="2" y="2" width="15" height="8" rx="2" fill="currentColor"/></svg>`;

function bindMood() {
  const sl = $("#mslider");
  const upd = () => {
    const m = +sl.value; S.mood = m; const mi = Math.round(m);
    $("#mpatch").innerHTML = patch({ mood: m, size: 160 });
    $("#mface").style.background = MOODTINT[mi];
    $("#mword").textContent = MOODWORD[mi]; $("#mhint").textContent = "No wrong answer. Patch just listens.";
    const k = $("#knob"); k.style.left = ((m - 1) / 4 * 100) + "%"; k.style.borderColor = "var(--ink)";
    sl.setAttribute("aria-valuetext", MOODWORD[mi]);
    $("#mnext").disabled = false; side();
  };
  sl.addEventListener("input", upd);
  if (V12) sl.addEventListener("keydown", e => { const k = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key]; if (!k) return; e.preventDefault(); sl.value = Math.max(1, Math.min(5, Math.round(+sl.value) + k)); upd(); });
  sl.addEventListener("change", () => { sl.value = Math.round(+sl.value * 2) / 2; upd(); });
}

function go(s, dir = 1) { stopTimer(); S.dir = dir; S.screen = s; S.sheet = null; render(); const v = $(".view"); if (v) v.scrollTop = 0; }
function toast(t) { S.toast = t; render(false); clearTimeout(toast.t); toast.t = setTimeout(() => { S.toast = null; render(false); }, 2400); }
function confetti() {
  const b = document.createElement("div"); b.className = "burst";
  const cols = ["#6C4CF1", "#FF9E7D", "#7FDDB0", "#FFD36B", "#8FA5F5", "#FF8FB1"];
  for (let i = 0; i < 70; i++) { const c = document.createElement("i"); c.style.left = Math.random() * 100 + "%"; c.style.background = cols[i % cols.length]; c.style.animationDelay = Math.random() * .5 + "s"; c.style.transform = `rotate(${Math.random() * 360}deg)`; b.appendChild(c); }
  $("#app").appendChild(b); setTimeout(() => b.remove(), 2600);
}
function gain(n) {
  const before = level(); S.sun += n; S.lastGain = n; const after = level();
  S.justUnlocked = null;
  if (after > before && GEAR_AT[after]) { S.justUnlocked = { scarf: "a scarf", headphones: "headphones", beanie: "a beanie" }[GEAR_AT[after]]; }
}
function startTimer() {
  stopTimer();
  let cue = 0;
  S.timer = setInterval(() => {
    if (S.secs > 0) S.secs--; cue++;
    const t = $("#btime"), c = $("#bcue");
    if (t) t.textContent = `${Math.floor(S.secs / 60)}:${String(S.secs % 60).padStart(2, "0")}`;
    if (c) c.textContent = (Math.floor(cue / 4) % 2) ? "Breathe out…" : "Breathe in…";
  }, 1000);
}
function stopTimer() { if (S.timer) clearInterval(S.timer); S.timer = null; }

function sheet() {
  if (S.sheet === "addhabit") return `<div class="sheet-bg" data-act="closesheet"></div><div class="sheet" role="dialog" aria-label="Add a habit"><div class="grab"></div><div class="h2">Add a small habit</div><p class="small muted mt8">Pick one. Small and specific works best.</p>
   <div class="stack mt12" style="gap:8px">${[["📵", "Phone-free breakfast"], ["💧", "Drink water before scrolling"], ["📖", "Read 10 pages before bed"], ["🧘", "One breathing break"]].map(([e, n]) => `<button class="chip" data-newhabit="${n}|${e}" style="justify-content:flex-start;min-height:50px;border-radius:16px">${e} ${n}</button>`).join("")}</div>
   <div class="h3 mt16">How many days a week?</div><div class="row mt8">${[3, 5, 7].map(g => `<button class="chip ${S.newGoal === g ? "on" : ""}" data-goal="${g}">${g} days</button>`).join("")}</div>
   <p class="small muted mt12">Start lower than you think. You can raise it later.</p><button class="btn ghost" data-act="closesheet">Cancel</button></div>`;
  if (S.sheet === "resetlearn") return `<div class="sheet-bg" data-act="closesheet"></div><div class="sheet" role="dialog"><div class="grab"></div><div class="h2">Reset what Patch learned?</div><p class="small muted mt8">Patch forgets your patterns and goes back to its starting guesses. Your journal and habits stay.</p><button class="btn mt16" data-act="doreset">Reset</button><button class="btn ghost" data-act="closesheet">Keep it</button></div>`;
  if (S.sheet === "call") return `<div class="sheet-bg" data-act="closesheet"></div><div class="sheet" role="dialog"><div class="grab"></div><div class="h2">Call Tele MANAS?</div><p class="small muted mt8">Free, confidential mental health support from the Government of India, any time. In this prototype nothing is dialled.</p><button class="btn mt16" data-act="closesheet">${ic("call")} Call 14416</button><button class="btn ghost" data-act="closesheet">Not now</button></div>`;
  return "";
}

document.addEventListener("click", e => {
  const el = e.target.closest("[data-go],[data-back],[data-act],[data-tag],[data-st],[data-man],[data-tick],[data-habit],[data-jc],[data-js],[data-sw],[data-gear],[data-newhabit],[data-goal],[data-jump],[data-sim]");
  if (!el) return;
  const d = el.dataset;
  if (d.jump) { if (d.jump !== "mood" && d.jump !== "screen" && !S.result && ["plan", "break", "reward"].includes(d.jump)) { S.mood = S.mood ?? 2; makePlan(); } if (d.jump === "break") S.startedBreak = S.result.plan.find(i => i.kind === "break") || null; go(d.jump); return; }
  if (d.sim) return sim(d.sim);
  if (d.go) { if (d.go === "break-quick") { S.startedBreak = null; S.secs = 5 * 60; S.ticks = {}; go("break-quick"); startTimer(); return; } go(d.go); return; }
  if (d.back) return go(d.back, -1);
  if (d.tag) { const t = d.tag; S.tags = S.tags.includes(t) ? S.tags.filter(x => x !== t) : S.tags.concat(t); render(false); return; }
  if (d.st) { S.stMode = d.st; render(false); return; }
  if (d.man) { S.man[d.man] = Math.max(0, Math.min(600, S.man[d.man] + +d.d)); render(false); return; }
  if (d.tick) { S.ticks[d.tick] = !S.ticks[d.tick]; render(false); return; }
  if (d.habit) { const h = S.habits.find(x => x.id === d.habit); h.week[6] = h.week[6] ? 0 : 1; if (h.week[6]) { h.streak++; gain(10); render(false); confettiSmall(el); toast("+10 ☀️ Patch is proud of you"); } else { h.streak = Math.max(0, h.streak - 1); S.sun -= 10; render(false); } return; }
  if (d.jc) { S.jColor = +d.jc; render(false); return; }
  if (d.js) { S.jSticker = d.js; render(false); return; }
  if (d.sw) { S.set[d.sw] = !S.set[d.sw]; render(false); return; }
  if (d.gear) { S.gearOn = S.gearOn.includes(d.gear) ? S.gearOn.filter(g => g !== d.gear) : [d.gear]; render(false); return; }
  if (d.goal) { S.newGoal = +d.goal; render(false); return; }
  if (d.newhabit) { const [n, em] = d.newhabit.split("|"); S.habits.push({ id: "h" + Date.now(), name: n, emo: em, bg: "var(--butter)", week: [0, 0, 0, 0, 0, 0, 0], streak: 0, goal: S.newGoal || 5 }); S.sheet = null; render(false); toast("Added. Start small, keep it kind."); return; }
  const a = d.act;
  if (a === "plan") { makePlan(); S.skipped = {}; const ch = S.habits.find(x => x.id === "checkin"); if (V11 && !ch.week[6]) { ch.week[6] = 1; ch.streak++; S.streak = ch.streak; gain(10); } go("plan"); setTimeout(() => toast("✨ Plan ready"), 350); return; }
  if (a === "startbreak") { S.startedBreak = S.result.plan.find(i => i.id === d.id); S.secs = S.startedBreak.mins * 60; S.ticks = {}; go("break"); startTimer(); return; }
  if (a === "skiptime") { S.secs = 0; const t = $("#btime"); if (t) t.textContent = "0:00"; return; }
  if (a === "donebreak") {
    stopTimer(); const ticked = Object.keys(S.ticks).filter(k => S.ticks[k]);
    if (S.startedBreak) S.skipped[S.startedBreak.id] = "done";
    // what she ticked is added to today's record so learning sees it
    if (S.startedBreak) S.hist.push({ mood: Math.round(S.mood || 3), screen: totalScreen(), weekday: S.weekday, offered: S.startedBreak.acts.concat(S.startedBreak.fresh ? [S.startedBreak.fresh] : []).map(x => ({ act: x, done: !!S.ticks[x] })), checkin: S.now, nudges: [] });
    gain(ticked.length ? 30 : 15); go("reward"); setTimeout(confetti, 200); return;
  }
  if (a === "undo") { delete S.skipped[d.id]; render(false); return; }
  if (a === "skip") { S.skipped[d.id] = "skip"; render(false); toast("No problem. Patch won't ask again tonight."); return; }
  if (a === "okay") { S.skipped[d.id] = "done"; gain(5); render(false); toast("Done. +5 ☀️"); return; }
  if (a === "focus") { S.skipped[d.id] = "done"; gain(10); render(false); toast("Focus on. Notifications muted for 25 min."); return; }
  if (a === "call") { S.sheet = "call"; render(false); return; }
  if (a === "friend") { toast("Opening your messages (not in the prototype)"); return; }
  if (a === "prompt") { S.promptIx = (S.promptIx + 1) % PROMPTS.length; render(false); return; }
  if (a === "savej") { const t = ($("#jtext").value || "").trim(); if (!t) { toast("Write a line first"); return; } S.journal.unshift({ d: "Today", t, c: S.jColor, s: S.jSticker }); S.jText = ""; gain(10); const h = S.habits.find(x => x.id === "good"); if (!h.week[6]) { h.week[6] = 1; h.streak++; } render(false); toast("Saved. Only you can see this. +10 ☀️"); return; }
  if (a === "tipnext") { if (S.tip === TIPS.length - 1) { S.tip = 0; go("home", -1); } else { S.tip++; render(false); } return; }
  if (a === "tipprev") { S.tip = Math.max(0, S.tip - 1); render(false); return; }
  if (a === "tiphabit") { const t = TIPS[S.tip]; S.habits.push({ id: "t" + S.tip, name: t.title, emo: t.e, bg: "var(--butter)", week: [0, 0, 0, 0, 0, 0, 0], streak: 0, goal: 5 }); toast("Added to your habits"); return; }
  if (a === "addhabit") { S.sheet = "addhabit"; S.newGoal = 5; render(false); return; }
  if (a === "resetlearn") { S.sheet = "resetlearn"; render(false); return; }
  if (a === "doreset") { S.hist = []; S.sheet = null; if (S.mood != null) makePlan(); render(false); toast("Patch has forgotten your patterns"); return; }
  if (a === "closesheet") { S.sheet = null; render(false); return; }
  if (a === "banner") { const b = S.banner; S.banner = null; if (b.go === "break-quick") { S.startedBreak = null; S.secs = 5 * 60; S.ticks = {}; go("break-quick"); startTimer(); } else go(b.go); return; }
});
function confettiSmall(el) { const r = el.getBoundingClientRect(), host = $("#app").getBoundingClientRect(); for (let i = 0; i < 10; i++) { const s = document.createElement("span"); s.textContent = ["✨", "☀️", "🌱"][i % 3]; s.style.cssText = `position:absolute;left:${r.left - host.left + 14}px;top:${r.top - host.top}px;z-index:70;pointer-events:none;transition:all .8s ease-out;font-size:16px`; $("#app").appendChild(s); requestAnimationFrame(() => { s.style.transform = `translate(${(Math.random() - .5) * 120}px,${-40 - Math.random() * 60}px)`; s.style.opacity = 0; }); setTimeout(() => s.remove(), 900); } }

function sim(k) {
  if (k === "notify") { const n = AI.liveNudge("long", 16 * 60 + 30, PROFILE, 0, S.hist); S.banner = { text: n.text, go: "break-quick" }; render(false); setTimeout(() => { if (S.banner) { S.banner = null; render(false); } }, 6000); }
  if (k === "walk") { const n = AI.liveNudge("walk", 17 * 60 + 15, PROFILE, 1, S.hist); S.banner = { text: n.text, go: "break-quick", cta: "Go" }; render(false); setTimeout(() => { if (S.banner) { S.banner = null; render(false); } }, 6000); }
  if (k === "quiet") { const n = AI.liveNudge("long", 23 * 60 + 20, PROFILE, 0, S.hist); toast(`11:20 pm nudge blocked · ${n.why}`); }
  if (k === "safety") { S.safety = !S.safety; if (S.mood == null) S.mood = 2; makePlan(); go("plan"); }
  if (k === "reset") { stopTimer(); S = fresh(); render(); }
}

/* desktop side panel: inside the AI */
const RULES = [["S1", "3 low check-ins in a row → support card first", "safe"], ["R1", "Mood below 3 and over 2 h of screen → 20-min break (brief's rule)"], ["R2", "Mood 3+ and over your goal → 10-min break"], ["R3", "Good mood and under goal → praise, no break"], ["R4", "Social over budget → pause before social apps"], ["R5", "Mood below 3 → write one good thing"], ["R6", "Study left or deadline in 3 days → focus block"], ["R7", "Every evening → phone on the charger"]];
function side() {
  const box = $("#ai"); if (!box) return;
  document.querySelectorAll("[data-jump]").forEach(b => b.classList.toggle("on", b.dataset.jump === (S.screen === "break-quick" ? "break" : S.screen)));
  const m = S.mood == null ? null : Math.round(S.mood);
  const preview = m == null ? null : AI.buildPlan({ mood: S.mood, screen: totalScreen(), social: social(), now: S.now, weekday: S.weekday, deadlineDays: 3 }, PROFILE, S.safety ? S.hist.slice(0, -2).concat([{ mood: 2 }, { mood: 1 }]) : S.hist);
  const fired = preview ? preview.fired.map(f => f.id) : [];
  const L = AI.learn(S.hist);
  box.innerHTML = `<div class="small" style="font-weight:700">Inputs: mood <b>${m ?? "–"}</b> · screen <b>${hm(totalScreen())}</b> · social <b>${social()} min</b> · time <b>${fmt(S.now)}</b> · history <b>${S.hist.length} days</b></div>
   ${RULES.map(([id, t, c]) => `<div class="rule ${fired.includes(id) ? (c || "") : "off"}"><b>${id}</b><span>${t}</span></div>`).join("")}
   <div class="small" style="font-weight:800;margin-top:4px">Learning ${L.on ? "on" : "off"} (needs 5 days)</div>
   ${L.notes.map(n => `<div class="rule"><b style="background:var(--lav);color:var(--purple-d)">L</b><span>${n}</span></div>`).join("")}
   ${preview && preview.dropped.length ? `<div class="rule"><b style="background:var(--butter);color:var(--gold)">G3</b><span>Kept to 3 items, dropped ${preview.dropped.join(", ")}</span></div>` : ""}`;
}

window.addEventListener("keydown", e => { if (e.key === "Escape" && S.sheet) { S.sheet = null; render(false); } });
render();
})();
