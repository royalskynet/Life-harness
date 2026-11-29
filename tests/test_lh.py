import copy
import json
import subprocess
import sys
import tempfile
import unittest
import datetime
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LH = ROOT / "skills/life-harness/scripts/lh.py"
TEMPLATE = ROOT / "skills/life-harness/templates/state.json"

import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("lh", LH)
_lh = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_lh)
validate_state = _lh.validate_state


def state():
    return {
        "version": 1,
        "timezone": "Asia/Taipei",
        "settings": {"max_daily_reminders": 5, "quiet_hours": [], "mute_dates": [], "holidays": [], "review_weekday": 2},
        "areas": [{"id": "health", "name": "健康", "enabled": True, "ideal": "精神好", "principles": [{"id": "hp", "text": "先保睡眠"}]}],
        "milestones": [],
        "projects": [{"id": "proj", "area": "health", "title": "experiment", "status": "active", "start": "2026-01-01", "last_activity": "2026-01-01"}],
        "rules": [],
        "records": [],
        "events": [],
        "deadlines": [],
    }


def rule(rid="r1", start="20:00", end="21:00", priority=50, area="health", ref="proj"):
    return {
        "id": rid, "type": "advance", "area": area,
        "cue": {"kind": "time_window", "start": start, "end": end, "days": ["all"]},
        "anchor": rid + " anchor", "action": rid + " action", "guard": {"completed_today": True, "once_per_day": True},
        "outcome": {"kind": "done"}, "ref": ref, "enabled": True, "priority": priority,
    }


def ev(ts, rid, action, **extra):
    return {"ts": ts, "rule_id": rid, "action": action, **extra}


class LHTest(unittest.TestCase):
    def run_lh(self, s, *args):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        path = Path(td.name) / "state.json"
        path.write_text(json.dumps(s, ensure_ascii=False), encoding="utf-8")
        return subprocess.run([sys.executable, str(LH), *args[:1], str(path), *args[1:]], text=True, capture_output=True)

    def decide(self, s, now):
        return self.run_lh(s, "decide", "--now", now)

    def test_template_validates(self):
        r = subprocess.run([sys.executable, str(LH), "validate", str(TEMPLATE)], text=True, capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.strip(), "OK")

    def test_validate_rejects_more_than_three_active_milestones_per_area(self):
        s = state()
        s["milestones"] = [{"id": f"m{i}", "area": "health", "title": str(i), "status": "active"} for i in range(4)]
        r = self.run_lh(s, "validate")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("must be <= 3", r.stderr)

    def test_cross_midnight_time_window(self):
        s = state(); s["rules"] = [rule(start="22:00", end="02:00")]
        hit = self.decide(s, "2026-11-29T23:30:00")
        miss = self.decide(s, "2026-11-30T03:00:00")
        self.assertEqual(len(json.loads(hit.stdout)), 1, hit.stderr)
        self.assertEqual(miss.stdout, "", miss.stderr)

    def test_cross_midnight_quiet_hours_suppress(self):
        s = state(); s["settings"]["quiet_hours"] = [{"start": "22:00", "end": "07:00"}]; s["rules"] = [rule(start="20:00", end="23:59")]
        r = self.decide(s, "2026-11-29T22:30:00")
        self.assertEqual(r.stdout, "", r.stderr)

    def test_daily_limit_and_legal_deadline_exemption(self):
        s = state(); s["settings"]["max_daily_reminders"] = 2
        s["areas"].append({"id": "legal", "name": "法務", "enabled": True, "ideal": "期限零漏失", "principles": [{"id": "lp", "text": "期限先處理"}]})
        s["rules"] = [rule("r1", priority=10), rule("r2", priority=20), rule("r3", priority=30)]
        s["rules"].append({
            "id": "deadline", "type": "tripwire", "area": "legal", "cue": {"kind": "deadline", "days": [7], "area": "legal"},
            "anchor": "早上期限檢查", "action": "查看期限下一步", "guard": {}, "outcome": {"kind": "done"}, "ref": "lp", "enabled": True, "priority": 100,
        })
        s["deadlines"] = [{"id": "d1", "area": "legal", "label": "A案補件", "date": (date(2026, 11, 29) + timedelta(days=7)).isoformat(), "status": "open"}]
        r = self.decide(s, "2026-11-29T20:30:00")
        items = json.loads(r.stdout)
        self.assertEqual(len(items), 3)
        self.assertEqual([x["rule_id"] for x in items], ["deadline", "r3", "r2"])

    def test_deadline_fires_only_on_configured_countdown_day(self):
        s = state()
        s["areas"].append({"id": "legal", "name": "法務", "enabled": True, "ideal": "期限零漏失", "principles": [{"id": "lp", "text": "期限先處理"}]})
        s["rules"] = [{"id": "deadline", "type": "tripwire", "area": "legal", "cue": {"kind": "deadline", "days": [7], "area": "legal"}, "anchor": "早上", "action": "處理期限", "guard": {}, "outcome": {}, "ref": "lp", "enabled": True}]
        s["deadlines"] = [{"id": "d1", "area": "legal", "label": "A案", "date": "2026-12-06", "status": "open"}]
        hit = self.decide(s, "2026-11-29T08:30:00")
        miss = self.decide(s, "2026-11-30T08:30:00")
        self.assertEqual(json.loads(hit.stdout)[0]["days_remaining"], 7)
        self.assertEqual(miss.stdout, "")

    def test_response_today_suppresses_repeat(self):
        s = state(); s["rules"] = [rule()]
        s["events"] = [ev("2026-11-29T20:00:00+08:00", "r1", "sent"), ev("2026-11-29T20:05:00+08:00", "r1", "done")]
        r = self.decide(s, "2026-11-29T20:30:00+08:00")
        self.assertEqual(r.stdout, "", r.stderr)

    def test_three_misses_double_interval_and_six_disable(self):
        s = state(); s["rules"] = [rule()]
        s["events"] = [ev("2026-11-25T20:00:00+08:00", "r1", "sent"), ev("2026-11-26T20:00:00+08:00", "r1", "sent"), ev("2026-11-27T20:00:00+08:00", "r1", "sent")]
        blocked = self.decide(s, "2026-11-28T20:30:00+08:00")
        allowed = self.decide(s, "2026-11-29T20:30:00+08:00")
        self.assertEqual(blocked.stdout, "")
        self.assertEqual(len(json.loads(allowed.stdout)), 1)

        s["events"] = [ev(f"2026-11-{20+i}T20:00:00+08:00", "r1", "sent") for i in range(6)]
        r = self.decide(s, "2026-11-29T20:30:00+08:00")
        self.assertEqual(r.stdout, "")
        a = self.run_lh(s, "audit", "--now", "2026-11-29T21:00:00+08:00")
        self.assertIn("auto_disabled", a.stdout)
        self.assertIn("r1", a.stdout)

    def test_threshold_requires_consecutive_days(self):
        s = state()
        s["rules"] = [{"id": "sleep", "type": "tripwire", "area": "health", "cue": {"kind": "threshold", "record_type": "sleep_hours", "operator": "<", "value": 7, "consecutive_days": 3}, "anchor": "睡前", "action": "關螢幕", "guard": {}, "outcome": {}, "ref": "hp", "enabled": True}]
        s["records"] = [{"date": "2026-11-27", "type": "sleep_hours", "value": 6.9}, {"date": "2026-11-28", "type": "sleep_hours", "value": 6.8}, {"date": "2026-11-29", "type": "sleep_hours", "value": 6.7}]
        hit = self.decide(s, "2026-11-29T09:00:00+08:00")
        self.assertEqual(len(json.loads(hit.stdout)), 1)
        s["records"][1]["value"] = 7.2
        miss = self.decide(s, "2026-11-29T09:00:00+08:00")
        self.assertEqual(miss.stdout, "")

    def test_legal_deadline_rejects_sensitive_extra_keys(self):
        s = state()
        s["deadlines"] = [{"id": "d1", "area": "legal", "label": "A案", "date": "2026-12-01", "status": "open", "strategy": "secret"}]
        r = self.run_lh(s, "validate")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("forbidden sensitive keys", r.stderr)


    def test_daily_limit_counts_reminders_already_sent_that_day(self):
        s = state(); s["settings"]["max_daily_reminders"] = 2
        s["rules"] = [rule("old", priority=30), rule("new", priority=20)]
        s["events"] = [ev("2026-11-29T08:30:00+08:00", "old", "sent"), ev("2026-11-29T08:31:00+08:00", "old", "done")]
        s["events"].append(ev("2026-11-29T09:00:00+08:00", "manual", "sent"))
        r = self.decide(s, "2026-11-29T20:30:00+08:00")
        self.assertEqual(r.stdout, "", r.stderr)

    def test_deadline_response_does_not_suppress_other_cases(self):
        s = state()
        s["areas"].append({"id": "legal", "name": "法務", "enabled": True, "ideal": "期限零漏失", "principles": [{"id": "lp", "text": "期限先處理"}]})
        s["rules"] = [{"id": "deadline", "type": "tripwire", "area": "legal", "cue": {"kind": "deadline", "days": [7], "area": "legal"}, "anchor": "早上", "action": "處理期限", "guard": {}, "outcome": {}, "ref": "lp", "enabled": True}]
        s["deadlines"] = [
            {"id": "d1", "area": "legal", "label": "A案", "date": "2026-12-06", "status": "open"},
            {"id": "d2", "area": "legal", "label": "B案", "date": "2026-12-06", "status": "open"},
        ]
        s["events"] = [ev("2026-11-29T08:30:00+08:00", "deadline", "sent", deadline_id="d1"), ev("2026-11-29T08:35:00+08:00", "deadline", "done")]
        r = self.decide(s, "2026-11-29T09:00:00+08:00")
        items = json.loads(r.stdout)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["deadline_id"], "d2")


    def make_experiment(self, **kw):
        x = {"id": "exp1", "area": "health", "hypothesis": "早睡改善睡眠", "record_type": "sleep_hours", "start": "2026-11-16", "end": "2026-11-29", "baseline_days": 7, "status": "active"}
        x.update(kw); return x

    def add_sleep(self, s, d, v):
        s["records"].append({"date": d, "type": "sleep_hours", "value": v, "source": "manual"})

    def test_care_fires_on_experiment_end_day_and_counts_to_cap(self):
        s = state(); s["settings"]["max_daily_reminders"] = 1
        s["experiments"] = [self.make_experiment()]
        r = self.decide(s, "2026-11-29T21:00:00+08:00")
        items = json.loads(r.stdout)
        care = [i for i in items if i.get("care")]
        self.assertEqual(len(care), 1)
        self.assertEqual(care[0]["rule_id"], "care_exp_exp1")
        # cap of 1 consumed by care or vice versa: total non-exempt <= 1
        self.assertLessEqual(len([i for i in items if not i.get("exempt_from_daily_limit")]), 1)

    def test_care_suppressed_after_sent_same_day(self):
        s = state()
        s["experiments"] = [self.make_experiment()]
        s["events"] = [ev("2026-11-29T08:30:00+08:00", "care_exp_exp1", "sent")]
        # remove weekly review interference: 2026-11-29 is Sunday(6); default review_weekday=6
        s["settings"]["review_weekday"] = 2
        r = self.decide(s, "2026-11-29T21:00:00+08:00")
        care = [i for i in json.loads(r.stdout or "[]") if i.get("care")] if r.stdout else []
        self.assertEqual([c for c in care if c["rule_id"] == "care_exp_exp1"], [])

    def test_experiment_report_compares_baseline_and_intervention(self):
        s = state()
        s["experiments"] = [self.make_experiment()]
        for i in range(7):
            d = (datetime.date(2026, 11, 9) + datetime.timedelta(days=i)).isoformat()
            self.add_sleep(s, d, 6.0)
        for i in range(14):
            d = (datetime.date(2026, 11, 16) + datetime.timedelta(days=i)).isoformat()
            self.add_sleep(s, d, 7.5)
        r = self.run_lh(s, "review", "--now", "2026-11-29T21:00:00+08:00")
        out = json.loads(r.stdout)
        ex = out["experiments"][0]
        self.assertEqual(ex["baseline"]["avg"], 6.0)
        self.assertEqual(ex["intervention"]["avg"], 7.5)
        self.assertEqual(ex["delta"], 1.5)
        kinds = [a["kind"] for a in out["audit"]]
        self.assertNotIn("experiment_needs_evaluation", kinds)  # end day is today, not past

    def test_audit_flags_unevaluated_experiment(self):
        s = state()
        s["experiments"] = [self.make_experiment(end="2026-11-20")]
        r = self.run_lh(s, "audit", "--now", "2026-11-29T12:00:00+08:00")
        kinds = [a["kind"] for a in json.loads(r.stdout)]
        self.assertIn("experiment_needs_evaluation", kinds)

    def test_validate_rejects_bad_experiment(self):
        s = state()
        s["experiments"] = [self.make_experiment(end="2026-11-16")]
        errs = validate_state(s)
        self.assertTrue(any("end must be after start" in e for e in errs))
        s["experiments"] = [self.make_experiment(area="mars")]
        errs = validate_state(s)
        self.assertTrue(any("unknown area" in e for e in errs))

    def test_weekly_review_care_on_review_weekday(self):
        s = state()
        s["settings"]["review_weekday"] = 6  # 2026-11-29 is Sunday
        r = self.decide(s, "2026-11-29T19:00:00+08:00")
        items = json.loads(r.stdout or "[]") if r.stdout else []
        self.assertIn("care_weekly_review", [i["rule_id"] for i in items])


    def test_stats_response_rate(self):
        s = state(); s["rules"] = [rule()]
        s["events"] = [ev("2026-11-28T20:00:00+08:00", "r1", "sent"), ev("2026-11-28T20:10:00+08:00", "r1", "done"), ev("2026-11-29T20:00:00+08:00", "r1", "sent")]
        r = self.run_lh(s, "stats")
        row = json.loads(r.stdout)[0]
        self.assertEqual(row["sent"], 2)
        self.assertEqual(row["response_rate"], 0.5)
        self.assertEqual(row["consecutive_unresponded"], 1)

    def test_duplicate_anchor_rejected(self):
        s = state(); s["rules"] = [rule("r1"), rule("r2")]
        s["rules"][1]["anchor"] = s["rules"][0]["anchor"]
        r = self.run_lh(s, "validate")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("anchor", r.stderr)

    def test_record_command_appends_response(self):
        s = state(); s["rules"] = [rule()]
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        p = Path(td.name) / "state.json"
        p.write_text(json.dumps(s), encoding="utf-8")
        r = subprocess.run([sys.executable, str(LH), "record", str(p), "r1", "done", "--now", "2026-11-29T20:30:00+08:00"], text=True, capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        saved = json.loads(p.read_text(encoding="utf-8"))
        self.assertEqual(saved["events"][0]["action"], "done")


if __name__ == "__main__":
    unittest.main()
