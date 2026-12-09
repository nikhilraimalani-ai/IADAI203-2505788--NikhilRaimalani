/* node ai/tests.js : checks the engine does what the docs say */
const assert = require("assert"), AI = require("./engine.js"), log = require("./sim/behaviour-log.json");
const P = AI.DEFAULT_PROFILE, T = (h, m = 0) => h * 60 + m;
const plan = (o, hist = []) => AI.buildPlan(Object.assign({ mood: 3, screen: 200, social: 30, now: T(21, 40), weekday: 2 }, o), P, hist);
const ids = r => r.plan.map(i => i.id);
let n = 0; const t = (name, f) => { f(); n++; console.log("ok", n, name); };
t("R1 brief rule: mood below 3 and over 2 h -> 20-min break", () => { const r = plan({ mood: 2, screen: 130 }); assert(ids(r).includes("R1")); assert.equal(r.plan.find(i => i.id === "R1").mins, 20); });
t("R1 does not fire at exactly 2 h", () => assert(!ids(plan({ mood: 2, screen: 120 })).includes("R1")));
t("R1 does not fire at mood 3", () => assert(!ids(plan({ mood: 3, screen: 200 })).includes("R1")));
t("R2: mood 3+ and over the goal -> 10-min break", () => { const r = plan({ mood: 3, screen: 260 }); assert.equal(r.plan.find(i => i.id === "R2").mins, 10); });
t("R3: good day gets praise and no break", () => { const r = plan({ mood: 4, screen: 200 }); assert(!r.plan.some(i => i.kind === "break")); assert(r.why.startsWith("Nice one")); });
t("R5: low mood adds the gratitude prompt", () => assert(ids(plan({ mood: 2, screen: 90 })).includes("R5")));
t("S1: three low check-ins put the support card first", () => {
  const h = [{ mood: 2 }, { mood: 1 }]; const r = plan({ mood: 2, screen: 300 }, h); assert.equal(r.plan[0].id, "S1"); assert(r.plan[0].detail.includes("14416")); });
t("G3: never more than 3 items", () => { for (let m = 1; m <= 5; m++) for (let s = 0; s <= 600; s += 30) assert(plan({ mood: m, screen: s, social: 200, deadlineDays: 1, now: T(19) }).plan.length <= 3); });
t("G1: nothing timed inside quiet hours except the wind-down", () => { const r = plan({ mood: 2, screen: 400, now: T(23, 10) }); r.plan.filter(i => i.time != null && i.kind !== "wind").forEach(i => assert(!AI.inQuiet(i.time, P))); });
t("G1/G2: pushes stop in quiet hours and after 3 a day", () => {
  assert(!AI.liveNudge("long", T(23, 15), P, 0).send); assert(!AI.liveNudge("long", T(16), P, 3).send); assert(AI.liveNudge("long", T(16), P, 1).send); assert(!AI.liveNudge("long", T(19), P, 0).send); });
t("Learning is off for 4 days and on from 5", () => { const h = log.rows.slice(0, 5); assert(!AI.learn(h.slice(0, 4)).on); assert(AI.learn(h).on); });
t("After 3 weeks, walking (her favourite) ranks first", () => assert.equal(AI.learn(log.rows).order[0], "walk"));
t("Check-in reminder moves before the learned dip", () => { const L = AI.learn(log.rows); assert(L.checkinTime <= L.dipTime - 30); });
t("Sundays are spotted only once there are two of them (from day 15)", () => { assert.equal(AI.learn(log.rows.slice(0, 13)).toughDay, undefined); assert.equal(AI.learn(log.rows.slice(0, 14)).toughDay, 0); });
t("On the hard day the break is 5 min longer", () => { const r = AI.buildPlan({ mood: 2, screen: 300, social: 30, now: T(20, 40), weekday: 0 }, P, log.rows.slice(0, 20)); assert.equal(r.plan.find(i => i.kind === "break").mins, 25); });
t("G5: a nudge ignored 3 times in a row rests", () => { const h = [1, 2, 3, 4, 5].map(i => ({ mood: 3, screen: 200, nudges: [{ type: "long", acted: i < 4 }] })); assert(!AI.learn(h).resting.long);
  const h2 = [1, 2, 3, 4, 5].map(i => ({ mood: 3, screen: 200, nudges: [{ type: "long", acted: i < 2 }] })); assert(AI.learn(h2).resting.long); assert(!AI.liveNudge("long", T(16), P, 0, h2).send); });
t("Learning never removes the support card", () => { const h = log.rows.slice(0, 19).concat([{ mood: 1, screen: 300 }]); assert.equal(AI.buildPlan({ mood: 2, screen: 300, now: T(20, 40), weekday: 6 }, P, h.concat([{ mood: 2 }])).plan[0].id, "S1"); });
t("No guilt words anywhere the user can see", () => {
  const bad = /\b(lazy|fail|failed|addict|too much|should have|bad habit|wasted)\b/i;
  for (let m = 1; m <= 5; m++) for (let s = 0; s <= 600; s += 60) { const r = plan({ mood: m, screen: s, social: 120, deadlineDays: 2, now: T(19, 30) }, log.rows); const txt = r.why + JSON.stringify(r.plan) + r.learned.notes.join(" "); assert(!bad.test(txt), txt); }
  ["long", "checkin", "walk", "wind"].forEach(k => assert(!bad.test(AI.liveNudge(k, T(16), P, 0).text))); });
console.log(`\nall ${n} tests passed`);
