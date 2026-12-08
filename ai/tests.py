"""
Tests for MindPatch's AI logic. Run: python tests.py
Each test checks one rule or guardrail, including the edges (exactly 2 hours, exactly mood 3, and so on).
"""
import json, unittest
from datetime import date, timedelta
import mindpatch_ai as ai

PROFILE = {"study_blocks": [{"days": [0, 1, 2, 3, 4], "start": "18:00", "end": "21:00"}],
           "sleep_goal": "23:45", "quiet": {"start": "23:30", "end": "07:00"},
           "social_budget": 30, "pause_apps": ["Instagram"], "cutoff": None}
MON = date(2026, 12, 7)


def day(**kw):
    d = {"date": MON, "mood": 3, "screen_min": 200, "social_min": 20, "sessions": [], "pickups": 40,
         "late_night_min": 0, "checkin_time": "21:41", "deadline": None}
    d.update(kw)
    return d


def history(n, **kw):
    """n past days, each with a check-in (so learning can switch on)."""
    out = []
    for i in range(n, 0, -1):
        h = day(date=MON - timedelta(days=i), offers=[], break_done=False, **kw)
        out.append(h)
    return out


class BriefRule(unittest.TestCase):
    """R1 is the example rule from the brief: mood < 3 and screen time > 2 hours -> 20-minute break."""

    def kinds(self, **kw):
        return [(i["rule"], i.get("length")) for i in ai.build_plan(day(**kw), PROFILE, [])["items"]]

    def test_fires_for_low_mood_and_over_two_hours(self):
        self.assertIn(("R1", 20), self.kinds(mood=2, screen_min=121))

    def test_mood_1_also_fires(self):
        self.assertIn(("R1", 20), self.kinds(mood=1, screen_min=400))

    def test_exactly_two_hours_does_not_fire(self):
        self.assertNotIn(("R1", 20), self.kinds(mood=2, screen_min=120))

    def test_mood_3_does_not_fire(self):
        self.assertNotIn(("R1", 20), self.kinds(mood=3, screen_min=400))

    def test_first_item_and_has_way_out(self):
        items = ai.build_plan(day(mood=2, screen_min=380), PROFILE, [])["items"]
        self.assertEqual(items[0]["rule"], "R1")
        self.assertIn("Not now", items[0]["actions"])


class OtherRules(unittest.TestCase):
    def test_r2_short_break_on_okay_heavy_day(self):
        items = ai.build_plan(day(mood=3, screen_min=301), PROFILE, [])["items"]
        self.assertEqual([(i["rule"], i["length"]) for i in items if i["kind"] == "break"], [("R2", 5)])

    def test_r2_not_on_good_day(self):
        items = ai.build_plan(day(mood=4, screen_min=500), PROFILE, [])["items"]
        self.assertFalse([i for i in items if i["kind"] == "break"])

    def test_r4_focus_block_fills_gap_up_to_45(self):
        dl = {"name": "IA", "days": 4, "due": "Friday"}
        items = ai.build_plan(day(mood=4, screen_min=200, deadline=dl, checkin_time="21:00"), PROFILE, [])["items"]
        f = [i for i in items if i["kind"] == "focus"][0]
        self.assertEqual(f["length"], 45)

    def test_r4_needs_25_free_minutes(self):
        dl = {"name": "IA", "days": 4, "due": "Friday"}
        items = ai.build_plan(day(mood=4, deadline=dl, checkin_time="22:25"), PROFILE, [])["items"]
        self.assertFalse([i for i in items if i["kind"] == "focus"])

    def test_r4_ignores_deadlines_over_a_week_away(self):
        dl = {"name": "IA", "days": 8, "due": "next week"}
        items = ai.build_plan(day(mood=4, deadline=dl, checkin_time="21:00"), PROFILE, [])["items"]
        self.assertFalse([i for i in items if i["kind"] == "focus"])

    def test_r5_winddown_one_hour_before_sleep(self):
        items = ai.build_plan(day(mood=4, screen_min=301), PROFILE, [])["items"]
        w = [i for i in items if i["kind"] == "winddown"][0]
        self.assertEqual(ai.clock(w["time"]), "10:45 pm")

    def test_r5_from_late_nights_even_on_light_day(self):
        h = history(5, late_night_min=45)
        items = ai.build_plan(day(mood=4, screen_min=150), PROFILE, h)["items"]
        self.assertTrue([i for i in items if i["kind"] == "winddown"])

    def test_winddown_never_cuts_into_break(self):
        items = ai.build_plan(day(mood=2, screen_min=400, checkin_time="22:40"), PROFILE, [])["items"]
        b = [i for i in items if i["kind"] == "break"][0]
        w = [i for i in items if i["kind"] == "winddown"][0]
        self.assertGreaterEqual(w["time"], b["time"] + b["length"])

    def test_r6_pause_apps_only_over_budget(self):
        self.assertEqual(ai.build_plan(day(social_min=31), PROFILE, [])["extras"]["pause_apps_on"], ["Instagram"])
        self.assertEqual(ai.build_plan(day(social_min=30), PROFILE, [])["extras"]["pause_apps_on"], [])

    def test_r7_tip_needs_three_long_sessions(self):
        self.assertIsNotNone(ai.build_plan(day(sessions=[40, 41, 50]), PROFILE, [])["extras"]["tip"])
        self.assertIsNone(ai.build_plan(day(sessions=[39, 41, 50]), PROFILE, [])["extras"]["tip"])

    def test_r9_digest_needs_study_block_tomorrow(self):
        fri = date(2026, 12, 11)   # Saturday has no study block
        self.assertNotIn("digest", ai.build_plan(day(date=fri, pickups=120), PROFILE, [])["extras"])
        self.assertIn("digest", ai.build_plan(day(pickups=120), PROFILE, [])["extras"])

    def test_r11_cutoff_replaces_winddown(self):
        p = dict(PROFILE, cutoff="01:00", sleep_goal="01:30", quiet={"start": "01:30", "end": "08:30"}, study_blocks=[])
        items = ai.build_plan(day(mood=3, screen_min=480, checkin_time="23:05"), p, [])["items"]
        w = [i for i in items if i["kind"] == "winddown"][0]
        self.assertEqual((w["rule"], ai.clock(w["time"])), ("R11", "1:00 am"))


class Guardrails(unittest.TestCase):
    def test_g1_no_push_in_quiet_hours_or_study_block(self):
        self.assertFalse(ai.live_nudge("C1", ai.mins("23:40"), PROFILE, MON, 0, None, [])[0])
        self.assertFalse(ai.live_nudge("R3", ai.mins("06:50"), PROFILE, MON, 0, None, [])[0])
        self.assertFalse(ai.live_nudge("R3", ai.mins("19:00"), PROFILE, MON, 0, None, [])[0])
        self.assertTrue(ai.live_nudge("R3", ai.mins("21:16"), PROFILE, MON, 0, None, [])[0])

    def test_g2_three_pushes_a_day(self):
        self.assertTrue(ai.live_nudge("C1", ai.mins("21:40"), PROFILE, MON, 2, None, [])[0])
        self.assertFalse(ai.live_nudge("C1", ai.mins("21:40"), PROFILE, MON, 3, None, [])[0])

    def test_g3_plan_never_more_than_three(self):
        h = history(2, mood=1)
        dl = {"name": "IA", "days": 2, "due": "Wednesday"}
        items = ai.build_plan(day(mood=1, screen_min=400, deadline=dl, checkin_time="21:00"), PROFILE, h)["items"]
        self.assertLessEqual(len(items), 3)

    def test_g4_pause_card_rules(self):
        t = ai.mins("19:00")   # inside the study block
        self.assertTrue(ai.live_nudge("pause", t, PROFILE, MON, 0, None, [], app="Instagram")[0])
        self.assertFalse(ai.live_nudge("pause", t, PROFILE, MON, 0, None, [], app="Maps")[0])
        self.assertFalse(ai.live_nudge("pause", t, PROFILE, MON, 0, t - 29, [], app="Instagram")[0])
        self.assertTrue(ai.live_nudge("pause", t, PROFILE, MON, 0, t - 30, [], app="Instagram")[0])
        self.assertFalse(ai.live_nudge("pause", ai.mins("16:00"), PROFILE, MON, 0, None, [], app="Instagram")[0])

    def test_g5_rest_after_three_skips(self):
        h = history(3)
        for d in h:
            d["offers"] = [{"key": "break", "outcome": "declined"}]
        items = ai.build_plan(day(mood=2, screen_min=400), PROFILE, h)["items"]
        self.assertFalse([i for i in items if i["kind"] == "break"])

    def test_g6_support_card_first_and_never_rested(self):
        h = history(2, mood=2)
        for d in h:
            d["offers"] = [{"key": "support", "outcome": "declined"}]
        items = ai.build_plan(day(mood=2, screen_min=400), PROFILE, h)["items"]
        self.assertEqual(items[0]["kind"], "support")

    def test_every_plan_item_with_a_button_has_an_exit_or_is_optional(self):
        items = ai.build_plan(day(mood=2, screen_min=400), PROFILE, history(2, mood=2))["items"]
        for i in items:
            if len(i["actions"]) > 1:
                self.assertIn("Not now", i["actions"])


class Learning(unittest.TestCase):
    def test_off_before_five_days(self):
        self.assertFalse(ai.learn(history(4), MON)["learning_on"])
        self.assertTrue(ai.learn(history(5), MON)["learning_on"])

    def test_needs_three_checkins(self):
        h = history(6)
        for d in h[:4]:
            d["mood"] = None
        self.assertFalse(ai.learn(h, MON)["learning_on"])

    def test_checkin_time_moves_to_real_time(self):
        h = history(5)
        for d, t in zip(h, ["21:40", "21:44", "21:46", "21:50", "21:45"]):
            d["checkin_time"] = t
        st = ai.learn(h, MON)
        self.assertEqual(ai.clock(ai.checkin_time(PROFILE, 0, st)), "9:40 pm")

    def test_default_checkin_before_learning(self):
        st = ai.learn([], MON)
        self.assertEqual(ai.clock(ai.checkin_time(PROFILE, 0, st)), "9:15 pm")       # 23:45 - 2.5 h
        self.assertEqual(ai.clock(ai.checkin_time(dict(PROFILE, study_blocks=[{"days": [0], "start": "19:30", "end": "21:45"}]), 0, st)), "9:45 pm")

    def test_activity_order_follows_what_user_does(self):
        h = history(6)
        for d in h:
            d["offers"] = [{"key": "breathe", "where": "break", "outcome": "completed"},
                           {"key": "stretch", "where": "break", "outcome": "shown"}]
        self.assertEqual(ai.learn(h, MON)["activity_order"][0], "breathe")

    def test_pause_card_picks_are_not_used_for_ranking(self):
        h = history(6)
        for d in h:
            d["offers"] = [{"key": "stretch", "where": "pause", "outcome": "shown"}] * 3
        self.assertEqual(ai.learn(h, MON)["activity_order"][0], "stretch")

    def test_new_idea_also_on_short_break(self):
        b = ai.build_plan(day(mood=3, screen_min=400), PROFILE, history(6))["items"][0]
        self.assertEqual((b["rule"], len(b["activities"])), ("R2", 1))
        self.assertIsNotNone(b["new_idea"])

    def test_new_ideas_take_turns(self):
        h = history(6)
        h[-1]["offers"] = [{"key": "new_idea:breathe", "outcome": "shown"}]
        self.assertEqual(ai.learn(h, MON)["explore"], "walk")

    def test_new_idea_is_extra_never_a_replacement(self):
        b = ai.build_plan(day(mood=2, screen_min=400), PROFILE, history(6))["items"][0]
        self.assertEqual(len(b["activities"]), 3)
        self.assertNotIn(b["new_idea"], b["activities"])

    def test_new_idea_offered_at_most_twice(self):
        h = history(6)
        h[-1]["offers"] = [{"key": "new_idea:breathe", "outcome": "shown"}] * 2
        self.assertNotEqual(ai.learn(h, MON)["explore"], "breathe")

    def test_heavy_day_line_never_above_5h(self):
        self.assertEqual(ai.learn(history(7, screen_min=500), MON)["heavy_min"], 300)
        self.assertEqual(ai.learn(history(7, screen_min=200), MON)["heavy_min"], 220)

    def test_insight_needs_three_days_each_side(self):
        h = history(6)
        for i, d in enumerate(h):
            d["break_done"] = i % 2 == 0
        self.assertIsNone(ai.learn(h, MON)["insight"])
        h = history(9)
        for i, d in enumerate(h):
            d["break_done"] = i % 2 == 0
            d["mood"] = 2 if i % 2 == 0 else 4      # after a break day comes a 4
        self.assertEqual(ai.learn(h, MON)["insight"]["diff"], 2.0)


class PrototypeMatch(unittest.TestCase):
    """The prototype's planner screen (06) must be exactly what the engine produces for Aanya on 7 December."""

    def test_aanya_monday(self):
        with open("results/aanya_example_learning.json", encoding="utf-8") as f:
            log = json.load(f)
        p = log[13]["plan"]
        got = [(i["title"], ai.clock(i["time"]), i.get("length")) for i in p["items"]]
        self.assertEqual(got, [("Phone-free break", "9:45 pm", 20), ("No-scroll IA block", "10:05 pm", 40), ("Wind-down", "10:45 pm", None)])
        self.assertEqual(p["items"][0]["activities"], ["stretch", "water", "breathe"])
        self.assertEqual(p["items"][0]["new_idea"], "eyes")
        self.assertEqual(p["pause_options"], ["stretch", "breathe", "water"])
        self.assertTrue(p["why"].startswith("You logged 😕 2/5 and 6h 20m on screens, 2h 05m of it social."))
        self.assertEqual(p["state"]["insight"]["diff"], 0.8)
        self.assertEqual(sum(d["any_done"] for d in log), 12)
        self.assertEqual(sum(d["break_done"] for d in log), 7)


if __name__ == "__main__":
    unittest.main(verbosity=1)
