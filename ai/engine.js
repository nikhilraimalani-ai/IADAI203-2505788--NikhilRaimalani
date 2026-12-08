/*
 MindPatch AI logic: JavaScript version of mindpatch_ai.py, used by the web simulator.
 It reads the same rules.json. parity_test.py checks that both versions give identical answers.
 Weekdays follow Python: Monday = 0 ... Sunday = 6.
*/
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory(require("./rules.json"));
  else root.MindPatchAI = factory(root.MINDPATCH_RULES);
})(typeof self !== "undefined" ? self : this, function (RULES) {
  const T = RULES.thresholds, LIM = RULES.limits, ACT = RULES.activities;
  const ACT_KEYS = Object.keys(ACT);
  const MOOD_FACE = { 1: "😞", 2: "😕", 3: "😐", 4: "🙂", 5: "😄" };
  const api = { RULES, learningEnabled: true };

  // ---------- helpers ----------
  const mins = (s) => { const [h, m] = s.split(":").map(Number); return h * 60 + m; };
  const night = (t) => (t < 720 ? t + 1440 : t);
  const rnd = (x, places = 0) => { const f = Math.pow(10, places); return Math.floor(x * f + 0.5) / f; };
  const ceil5 = (t) => Math.ceil(t / 5) * 5;
  const pad = (n) => String(n).padStart(2, "0");
  const hm = (m) => `${Math.floor(m / 60)}h ${pad(Math.floor(m) % 60)}m`;
  const clock = (t) => { t = ((Math.round(t) % 1440) + 1440) % 1440; const h = Math.floor(t / 60), m = t % 60; return `${(h % 12) || 12}:${pad(m)} ${h < 12 ? "am" : "pm"}`; };
  const median = (a) => { const s = [...a].sort((x, y) => x - y), n = s.length; return n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2; };
  const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
  const toDate = (d) => (d instanceof Date ? d : new Date(d + "T00:00:00Z"));
  const weekday = (d) => (toDate(d).getUTCDay() + 6) % 7;
  const daysBetween = (a, b) => Math.round((toDate(a) - toDate(b)) / 86400000);
  const article = (w) => ("AEIOU".includes(w[0].toUpperCase()) ? "an" : "a");
  const copy = (id) => RULES.rules.find((r) => r.id === id).copy;
  Object.assign(api, { mins, night, clock, hm });

  function studyBlockToday(profile, wd) {
    for (const b of profile.study_blocks || []) if (b.days.includes(wd)) return [night(mins(b.start)), night(mins(b.end))];
    return null;
  }
  function inQuiet(profile, t, wd) {
    t = night(t);
    const q0 = night(mins(profile.quiet.start)); let q1 = night(mins(profile.quiet.end));
    if (q1 <= q0) q1 += 1440;
    if (q0 <= t && t < q1) return "quiet hours";
    const sb = studyBlockToday(profile, wd);
    if (sb && sb[0] <= t && t < sb[1]) return "study block";
    return null;
  }

  // ---------- learning ----------
  function isRested(offers, key, today) {
    const mine = offers.filter((o) => o.key === key);
    const n = LIM.rest_after_ignored;
    if (mine.length < n) return false;
    const last = mine.slice(-n);
    if (last.every((o) => o.outcome === "declined" || o.outcome === "ignored")) return daysBetween(today, last[n - 1].date) <= LIM.rest_days;
    return false;
  }

  function learn(history, today) {
    const logged = history.filter((d) => d.mood !== null && d.mood !== undefined);
    const on = api.learningEnabled && history.length >= LIM.learning_after_days && logged.length >= LIM.learning_min_checkins;
    const offers = history.flatMap((d) => (d.offers || []).map((o) => ({ ...o, date: d.date })));
    const ticks = offers.filter((o) => o.where === "break");
    const scores = {};
    for (const a of ACT_KEYS) {
      const shown = ticks.filter((o) => o.key === a), done = shown.filter((o) => o.outcome === "completed");
      const k = LIM.prior_strength, prior = RULES.default_activity_prior[a];
      scores[a] = { shown: shown.length, done: done.length, score: rnd((done.length + prior * k) / (shown.length + k), 3) };
    }
    const def = RULES.default_activity_order;
    const rested = ["break", "focus", "winddown", "digest", "R3", "C1"].filter((k) => isRested(offers, k, today)).sort();
    let order, explore = null;
    if (on) {
      order = [...ACT_KEYS].sort((a, b) => scores[b].score - scores[a].score || def.indexOf(a) - def.indexOf(b));
      const offeredNew = {};
      for (const a of ACT_KEYS) offeredNew[a] = offers.filter((o) => o.key === "new_idea:" + a).length;
      const untried = def.filter((a) => scores[a].shown < LIM.explore_until_shown && offeredNew[a] < LIM.explore_until_shown && !order.slice(0, 3).includes(a));
      untried.sort((x, y) => offeredNew[x] - offeredNew[y]);   // take turns: least-offered idea goes next (stable sort)
      if (untried.length) explore = untried[0];
    } else order = [...def];

    const times = logged.filter((d) => d.checkin_time).map((d) => night(mins(d.checkin_time))).slice(-5);
    let checkin = null;
    if (on && times.length >= 2) checkin = rnd((median(times) - 5) / 5) * 5;

    const screens = history.filter((d) => d.screen_min !== null && d.screen_min !== undefined).map((d) => d.screen_min).slice(-7);
    let heavy = T.heavy_day_default_min;
    if (on && screens.length >= 5) heavy = Math.min(T.heavy_day_default_min, Math.max(T.r1_screen_min, median(screens) * T.heavy_day_margin));

    let insight = null;
    const last = history.slice(-14), ab = [], an = [];
    for (let i = 0; i < last.length - 1; i++) {
      const nxt = last[i + 1].mood;
      if (nxt === null || nxt === undefined || last[i].mood === null || last[i].mood === undefined) continue;
      (last[i].break_done ? ab : an).push(nxt);
    }
    const kk = LIM.insight_min_days_each_group;
    if (on && ab.length >= kk && an.length >= kk) {
      const diff = mean(ab) - mean(an);
      insight = { diff: rnd(diff, 1), n_break: ab.length, n_none: an.length, show: diff >= LIM.insight_min_difference };
    }
    return { learning_on: on, days_logged: logged.length, activity_scores: scores, activity_order: order, explore,
             rested, checkin_min: checkin, heavy_min: rnd(heavy), insight };
  }

  function checkinTime(profile, wd, state) {
    let t;
    const sb = studyBlockToday(profile, wd);
    if (state.checkin_min !== null) t = state.checkin_min;
    else { t = night(mins(profile.sleep_goal)) - T.checkin_before_sleep_min; if (sb) t = Math.max(t, sb[1]); }
    if (sb && sb[0] <= t && t < sb[1]) t = sb[1];
    return t;
  }

  function pauseCardOptions(state) {
    const o = state.activity_order;
    return [o.find((a) => a === "stretch" || a === "walk"), "breathe", o.find((a) => a === "water" || a === "eyes")];
  }

  // ---------- planner ----------
  function buildPlan(day, profile, history, now) {
    const today = day.date, wd = weekday(today);
    const state = learn(history, today);
    now = night(mins(now || day.checkin_time));
    const mood = day.mood, screen = day.screen_min, social = day.social_min;
    const trace = [], extras = {};
    let items = [];
    const fire = (rule, ok, reason) => { trace.push({ rule, fired: !!ok, reason }); return ok; };

    const recent = history.filter((d) => d.mood !== null && d.mood !== undefined).map((d) => d.mood).slice(-(T.support_low_days - 1)).concat([mood]);
    const s1 = recent.length === T.support_low_days && recent.every((m) => m <= T.low_mood_max);
    if (fire("S1", s1, `needs mood 2 or lower on 3 check-ins in a row; saw ${recent.join(", ")}`))
      items.push({ rule: "S1", kind: "support", title: "Talk to someone", time: null,
                   detail: "Tele MANAS 14416 is free and open 24/7. Or message someone you trust.", actions: ["See who to talk to", "Not now"] });

    let start = ceil5(now);
    const sb = studyBlockToday(profile, wd);
    if (sb && sb[0] <= start && start < sb[1]) start = sb[1];
    const sleep = night(mins(profile.sleep_goal));
    const cutoff = profile.cutoff ? night(mins(profile.cutoff)) : null;
    let windAt = cutoff !== null ? cutoff : sleep - T.winddown_before_sleep_min;
    let t = start;

    let r1 = mood < T.okay_mood && screen > T.r1_screen_min;
    fire("R1", r1, `needs mood below 3 and over 2h 00m on screens; saw mood ${mood}, ${hm(screen)}`);
    let r2 = !r1 && mood === T.okay_mood && screen > state.heavy_min;
    fire("R2", r2, r1 ? "skipped: R1 already gives a longer break" : `needs mood exactly 3 and over ${hm(state.heavy_min)} on screens; saw mood ${mood}, ${hm(screen)}`);
    if ((r1 || r2) && state.rested.includes("break")) {
      trace.push({ rule: "G5", fired: true, reason: "break was skipped 3 times in a row, resting it for 3 days" });
      r1 = r2 = false;
    }
    if (r1 || r2) {
      const length = r1 ? 20 : 5;
      const acts = r1 ? state.activity_order.slice(0, 3) : state.activity_order.slice(0, 1);
      let title = r1 ? "Phone-free break" : ACT[acts[0]].short;
      if (r1 && acts[0] === "walk") title = "Tech-free walk";
      items.push({ rule: r1 ? "R1" : "R2", kind: "break", time: t, length, title, activities: acts,
                   new_idea: state.explore, detail: acts.map((a) => ACT[a].label).join(", "),
                   actions: ["Start break", "Not now"] });
      t += length;
    }

    const dl = day.deadline;
    t = ceil5(t + T.break_buffer_min);
    const gap = windAt - t;
    let r4 = !!dl && dl.days >= 0 && dl.days <= T.deadline_days && gap >= T.focus_min;
    const seen = dl ? `${dl.name} in ${dl.days} days` : "no deadline";
    fire("R4", r4, `needs a deadline within 7 days and 25+ free minutes before wind-down; saw ${seen}, ${Math.max(gap, 0)} free minutes`);
    if (r4 && state.rested.includes("focus")) { trace.push({ rule: "G5", fired: true, reason: "focus block skipped 3 times in a row, resting it" }); r4 = false; }
    if (r4) items.push({ rule: "R4", kind: "focus", time: t, length: Math.min(T.focus_max, gap), title: `No-scroll ${dl.name} block`,
                         detail: `Social apps pause. Just your ${dl.name} and a timer.`, actions: ["Start"] });

    const budget = profile.social_budget !== undefined ? profile.social_budget : 30;
    const r6 = social > budget;
    fire("R6", r6, `needs social time over your ${budget}-min budget; saw ${hm(social)}`);
    extras.pause_apps_on = r6 ? profile.pause_apps || [] : [];

    const late = history.slice(-T.late_nights_window).map((d) => (d.late_night_min || 0) >= T.late_night_min);
    const lateNights = late.filter(Boolean).length;
    const r5 = screen > T.heavy_day_default_min || lateNights >= T.late_nights_needed || cutoff !== null;
    fire("R5", r5, `needs over 5h 00m on screens, late use on 3 of the last 5 nights, or your own cut-off; saw ${hm(screen)}, ${lateNights} late nights` + (cutoff !== null ? ", cut-off set" : ""));
    const brks = items.filter((i) => i.kind === "break").map((i) => i.time + i.length);
    const afterBreak = brks.length ? Math.max(...brks) : start;
    if (r5 && windAt >= start) {
      if (windAt < afterBreak) {
        trace.push({ rule: "R5", fired: true, reason: `wind-down moved to ${clock(afterBreak)} so it doesn't cut into the break` });
        windAt = afterBreak;
      }
      if (cutoff !== null) items.push({ rule: "R11", kind: "winddown", time: cutoff, title: "Your cut-off",
                                        detail: `You chose this. Heads-up at ${clock(cutoff - T.cutoff_heads_up_min)}.`, actions: [] });
      else items.push({ rule: "R5", kind: "winddown", time: windAt, title: "Wind-down", detail: "Phone on charger, an hour before sleep.", actions: [] });
    } else if (r5) trace.push({ rule: "R5", fired: false, reason: "wind-down time has already passed tonight" });

    const sbTom = studyBlockToday(profile, (wd + 1) % 7) !== null;
    const pickups = day.pickups || 0;
    const r9 = pickups >= T.pickups_high && sbTom;
    fire("R9", r9, `needs 80+ pickups and a study block tomorrow; saw ${pickups} pickups, ${sbTom ? "a" : "no"} study block tomorrow`);
    if (r9 && !state.rested.includes("digest")) extras.digest = "Group chats arrive together twice during tomorrow's study block.";

    const n40 = (day.sessions || []).filter((s) => s >= T.eye_session_min).length;
    const r7 = n40 >= T.eye_sessions_count;
    fire("R7", r7, `needs 3+ sessions of 40+ minutes; saw ${n40}`);
    extras.tip = r7 ? ["20-20-20 rule", copy("R7").replace("{n}", n40)] : null;

    const r8 = lateNights >= T.late_nights_needed;
    fire("R8", r8, `needs 30+ minutes after 11 pm on 3 of the last 5 nights; saw ${lateNights}`);
    extras.habit = r8 ? "Phone outside the bedroom" : null;

    const pr = { support: 0, break: 1, focus: 2, winddown: 3 };
    items.sort((a, b) => pr[a.kind] - pr[b.kind] || (a.time || 0) - (b.time || 0));
    const dropped = items.slice(LIM.max_plan_items);
    items = items.slice(0, LIM.max_plan_items);
    for (const d of dropped) trace.push({ rule: "G3", fired: true, reason: `plan already has 3 items, dropped ${d.title}` });
    items.sort((a, b) => (a.time !== null) - (b.time !== null) || (a.time || 0) - (b.time || 0));

    return { items, why: whyText(day, items), learning_note: learningNote(items, state), extras, trace, state, pause_options: pauseCardOptions(state) };
  }

  function whyText(day, items) {
    const kinds = {}; for (const i of items) kinds[i.kind] = i;
    let s = `You logged ${MOOD_FACE[day.mood]} ${day.mood}/5 and ${hm(day.screen_min)} on screens`;
    s += day.social_min ? `, ${hm(day.social_min)} of it social.` : ".";
    if (kinds.support) s += " It's been a heavy few days, so talking to someone comes first.";
    if (kinds.break && kinds.break.rule === "R1") s += " When mood is low and screen time is high, a real break helps more than another scroll.";
    else if (kinds.break) s += " It's a busier screen day than usual for you, so one short break.";
    if (kinds.focus) s += ` You have ${article(day.deadline.name)} ${day.deadline.name} due ${day.deadline.due}, so I kept one focus block.`;
    if (!items.length) s += " Nothing needs fixing tonight. Enjoy your evening.";
    return s.split("0h 00m").join("0 min");
  }

  function learningNote(items, state) {
    const b = items.find((i) => i.kind === "break");
    if (!b || !state.learning_on) return b ? "Learning your patterns: ideas are in the starting order for now." : null;
    let s = "Ideas you actually do come first.";
    if (b.new_idea) s += ` One new idea to try: ${ACT[b.new_idea].short.toLowerCase()}.`;
    return s;
  }

  function liveNudge(kind, t, profile, today, sentToday, lastPause, history, app, inFocus) {
    const wd = weekday(today), state = learn(history, today);
    if (["C1", "R3", "R11"].includes(kind)) {
      const q = inQuiet(profile, t, wd);
      if (q) return [false, `G1: ${q}`];
      if (sentToday >= LIM.max_push_per_day) return [false, "G2: already 3 notifications today"];
      if (state.rested.includes(kind)) return [false, "G5: ignored 3 times in a row, resting"];
      return [true, "ok"];
    }
    if (kind === "pause") {
      if (!(profile.pause_apps || []).includes(app)) return [false, "G4: not an app you picked"];
      const cutoff = profile.cutoff ? night(mins(profile.cutoff)) : null;
      const ctx = inFocus || inQuiet(profile, t, wd) === "study block" || night(t) >= night(mins(T.late_night_start)) || (cutoff !== null && night(t) >= cutoff);
      if (!ctx) return [false, "G4: not in a focus block, study block or late at night"];
      if (lastPause !== null && lastPause !== undefined && night(t) - night(lastPause) < LIM.pause_cooldown_min) return [false, "G4: pause card shown less than 30 min ago"];
      return [true, "ok"];
    }
    return [false, "unknown nudge"];
  }

  Object.assign(api, { learn, buildPlan, checkinTime, pauseCardOptions, liveNudge, studyBlockToday, inQuiet, weekday });
  return api;
});
