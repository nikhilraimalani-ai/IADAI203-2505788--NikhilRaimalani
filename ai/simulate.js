/* 21-day behaviour log for the persona Aanya (SIMULATED, not real data).
   Each evening the engine plans using only the days before it, then a simple model of
   Aanya decides what she does. Run: node ai/simulate.js  -> ai/sim/behaviour-log.json */
const fs = require("fs"), path = require("path");
const AI = require("./engine.js");

let seed = 20261130;
const rnd = () => (seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296;
const around = (c, spread) => Math.round(c + (rnd() * 2 - 1) * spread);

// Aanya's habits, written from her persona: walks and water yes, breathing exercises rarely.
const LIKES = { walk: .85, water: .7, music: .6, stretch: .35, doodle: .45, window: .3, breathe: .15 };
const START = new Date(Date.UTC(2026, 10, 30)); // Mon 30 Nov 2026
// authored moods: Sundays (before the week) are low, a deadline week in the middle
//            M  T  W  T  F  S  S
const MOODS = [3, 3, 2, 3, 4, 4, 2,  3, 2, 3, 3, 4, 4, 2,  3, 3, 3, 4, 4, 5, 2];
const SCREEN = [290, 300, 365, 260, 210, 300, 330,  280, 350, 250, 240, 190, 280, 320,  260, 250, 230, 200, 240, 210, 310];
const SOCIAL = [80, 95, 120, 70, 50, 140, 115,  85, 125, 60, 55, 40, 130, 110,  70, 65, 55, 45, 90, 60, 100];
const DEADLINE = [null, 4, 3, 2, 1, null, null,  null, 3, 2, 1, null, null, null,  null, null, 5, 4, 3, null, null];

const profile = AI.DEFAULT_PROFILE, history = [], rows = [];
for (let i = 0; i < MOODS.length; i++) {
  const date = new Date(START.getTime() + i * 864e5), weekday = date.getUTCDay();
  const L0 = AI.learn(history);
  const reminder = L0.on && L0.checkinTime != null ? L0.checkinTime : AI.defaultReminder(profile);
  const checkin = reminder + around(12, 6);   // she checks in a few minutes after the reminder
  const today = { mood: MOODS[i], screen: SCREEN[i], social: SOCIAL[i], now: checkin, weekday, deadlineDays: DEADLINE[i] };
  const out = AI.buildPlan(today, profile, history);
  const brk = out.plan.find(p => p.kind === "break");
  const offered = [];
  let tookBreak = false;
  if (brk) {
    const shown = brk.acts.concat(brk.fresh ? [brk.fresh] : []);
    tookBreak = rnd() < 0.75;
    const ranked = [...shown].sort((a, b) => LIKES[b] - LIKES[a]);
    shown.forEach(a => offered.push({ act: a, done: tookBreak && (a === ranked[0] ? rnd() < LIKES[a] + .1 : rnd() < LIKES[a] * .5) }));
  }
  const nudges = [{ type: "long", acted: rnd() < .5 }];
  const rec = {
    day: i + 1, date: date.toISOString().slice(0, 10), weekday, mood: MOODS[i], screen: SCREEN[i], social: SOCIAL[i], goal: profile.screenGoal,
    reminder, checkin, dipTime: around(21 * 60, 15), deadlineDays: DEADLINE[i], offered, nudges, tookBreak
  };
  rows.push({
    ...rec, learningOn: out.learned.on, plan: out.plan.map(p => ({ id: p.id, title: p.title, time: p.time == null ? null : AI.fmt(p.time), acts: p.acts, fresh: p.fresh || null })),
    fired: out.fired.map(f => f.id), why: out.why, notes: out.learned.notes, order: out.learned.order.slice(0, 3), scores: out.learned.scores
  });
  history.push(rec);
}
fs.mkdirSync(path.join(__dirname, "sim"), { recursive: true });
fs.writeFileSync(path.join(__dirname, "sim", "behaviour-log.json"), JSON.stringify({ note: "SIMULATED data for the persona Aanya. Not real users.", profile, rows }, null, 1));
// history for the prototype: days 1-8, so 'today' in the app is day 9 (Tue 8 Dec) with learning on
fs.writeFileSync(path.join(__dirname, "sim", "prototype-history.js"), "window.MP_HISTORY=" + JSON.stringify(history.slice(0, 8)) + ";");
rows.forEach(r => console.log(r.day, r.date, "mood", r.mood, "scr", r.screen, r.learningOn ? "L" : "-", r.fired.join(","), "|", r.plan.map(p => `${p.id}@${p.time}`).join(" "), "|", r.order.join(">"), r.plan.find(p => p.fresh) ? "new:" + r.plan.find(p => p.fresh).fresh : "", r.tookBreak ? "took" : ""));
console.log(rows[rows.length-1].notes);
