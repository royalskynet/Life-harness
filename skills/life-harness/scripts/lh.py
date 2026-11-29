#!/usr/bin/env python3
"""Life-harness state validator, reminder decider, feedback recorder and auditor.

Stdlib only. Machine-readable state is JSON; stdout is JSON for machine use.
"""
import argparse
import json
import os
import sys
from datetime import datetime, date, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

RESPONSES = {"done", "deferred", "skipped"}
EVENT_ACTIONS = RESPONSES | {"sent", "expired"}
RULE_TYPES = {"advance", "tripwire"}
CUE_KINDS = {"time_window", "threshold", "deadline", "message"}
DAY_NAMES = {"weekday", "workday", "weekend", "holiday", "mon", "tue", "wed", "thu", "fri", "sat", "sun", "all"}
LEGAL_DEADLINE_KEYS = {"id", "area", "label", "date", "status", "created_at", "completed_at", "last_reminded_date"}


class LHError(Exception):
    pass


def load_state(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise LHError(f"state file not found: {path}")
    except json.JSONDecodeError as e:
        raise LHError(f"state file is not valid JSON: {e}")


def save_state(path, state):
    path = Path(path)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")
    os.replace(tmp, path)


def tz_for(state):
    try:
        return ZoneInfo(state.get("timezone", "Asia/Taipei"))
    except ZoneInfoNotFoundError:
        raise LHError(f"unknown timezone: {state.get('timezone')}")


def parse_now(state, value=None):
    tz = tz_for(state)
    if not value:
        return datetime.now(tz)
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as e:
        raise LHError(f"invalid --now timestamp: {value}") from e
    return dt.replace(tzinfo=tz) if dt.tzinfo is None else dt.astimezone(tz)


def parse_hm(value):
    try:
        return time.fromisoformat(value)
    except (TypeError, ValueError) as e:
        raise LHError(f"invalid HH:MM time: {value}") from e


def in_span(moment, start, end):
    """Inclusive start, exclusive end; supports spans crossing midnight."""
    if start <= end:
        return start <= moment < end
    return moment >= start or moment < end


def parse_date(value):
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError) as e:
        raise LHError(f"invalid ISO date: {value}") from e


def settings(state):
    return state.get("settings", {})


def quiet_now(state, now):
    for span in settings(state).get("quiet_hours", []):
        if in_span(now.time(), parse_hm(span.get("start")), parse_hm(span.get("end"))):
            return True
    return False


def muted_today(state, now):
    return now.date().isoformat() in settings(state).get("mute_dates", [])


def day_matches(days, state, day):
    if not days or "all" in days:
        return True
    holidays = set(settings(state).get("holidays", []))
    iso = day.isoformat()
    weekday = day.weekday() < 5 and iso not in holidays
    names = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"][day.weekday()]
    checks = {
        "weekday": weekday,
        "workday": weekday,
        "weekend": day.weekday() >= 5,
        "holiday": iso in holidays,
        names: True,
    }
    return any(checks.get(str(d), False) for d in days)


def ids_in_state(state):
    ids = set()
    for area in state.get("areas", []):
        ids.add(area.get("id"))
        ids.update(p.get("id") for p in area.get("principles", []))
    ids.update(m.get("id") for m in state.get("milestones", []))
    ids.update(p.get("id") for p in state.get("projects", []))
    ids.update(x.get("id") for x in state.get("experiments", []))
    return ids


def validate_state(state):
    errors = []
    if not isinstance(state, dict):
        return ["state root must be an object"]
    if state.get("version") != 1:
        errors.append("version must be 1")
    try:
        tz_for(state)
    except LHError as e:
        errors.append(str(e))
    limit = settings(state).get("max_daily_reminders", 5)
    if not isinstance(limit, int) or limit < 1:
        errors.append("settings.max_daily_reminders must be a positive integer")

    areas = state.get("areas", [])
    if not isinstance(areas, list) or not areas:
        errors.append("areas must be a non-empty list")
    area_ids = [a.get("id") for a in areas if isinstance(a, dict)]
    if len(area_ids) != len(set(area_ids)):
        errors.append("area ids must be unique")
    if not 1 <= len(area_ids) <= 7:
        errors.append("area count must be 1..7")

    known = ids_in_state(state)
    active_projects = [p for p in state.get("projects", []) if p.get("status", "active") == "active"]
    experiments = state.get("experiments", [])
    active_experiments = [x for x in experiments if x.get("status", "active") == "active"]
    if len(active_projects) + len(active_experiments) > 3:
        errors.append("active projects/experiments must be <= 3")
    for ex in experiments:
        xid = ex.get("id", "<missing id>")
        for key in ("id", "area", "hypothesis", "record_type", "start", "end"):
            if key not in ex:
                errors.append(f"experiment {xid} missing {key}")
        if ex.get("area") not in area_ids:
            errors.append(f"experiment {xid} references unknown area {ex.get('area')}")
        try:
            start_d = parse_date(ex.get("start"))
            end_d = parse_date(ex.get("end"))
            if end_d <= start_d:
                errors.append(f"experiment {xid} end must be after start")
        except LHError as e:
            errors.append(f"experiment {xid}: {e}")
    for area_id in area_ids:
        count = sum(1 for m in state.get("milestones", []) if m.get("area") == area_id and m.get("status", "active") == "active")
        if count > 3:
            errors.append(f"active milestones for area {area_id} must be <= 3")

    anchors = {}
    for rule in state.get("rules", []):
        rid = rule.get("id", "<missing id>")
        for key in ("id", "type", "area", "cue", "anchor", "action", "ref"):
            if key not in rule:
                errors.append(f"rule {rid} missing {key}")
        if rule.get("type") not in RULE_TYPES:
            errors.append(f"rule {rid} type must be advance or tripwire")
        if rule.get("area") not in area_ids:
            errors.append(f"rule {rid} references unknown area {rule.get('area')}")
        if rule.get("ref") not in known:
            errors.append(f"rule {rid} references unknown ref {rule.get('ref')}")
        cue = rule.get("cue", {})
        kind = cue.get("kind")
        if kind not in CUE_KINDS:
            errors.append(f"rule {rid} cue.kind must be one of {sorted(CUE_KINDS)}")
        elif kind == "time_window":
            for key in ("start", "end"):
                try:
                    parse_hm(cue.get(key))
                except LHError as e:
                    errors.append(f"rule {rid}: {e}")
            bad = set(cue.get("days", [])) - DAY_NAMES
            if bad:
                errors.append(f"rule {rid} has unknown day selectors: {sorted(bad)}")
        elif kind == "threshold":
            if cue.get("operator") not in {"<", "<=", ">", ">=", "=="}:
                errors.append(f"rule {rid} threshold operator invalid")
            if not isinstance(cue.get("value"), (int, float)):
                errors.append(f"rule {rid} threshold value must be numeric")
            if int(cue.get("consecutive_days", 1)) < 1:
                errors.append(f"rule {rid} consecutive_days must be positive")
            if not cue.get("record_type"):
                errors.append(f"rule {rid} threshold missing record_type")
        elif kind == "deadline":
            if not cue.get("days") or not all(isinstance(x, int) and x >= 0 for x in cue.get("days", [])):
                errors.append(f"rule {rid} deadline days must be non-negative integers")
        elif kind == "message" and not cue.get("keywords"):
            errors.append(f"rule {rid} message cue missing keywords")
        if rule.get("enabled", True) and rule.get("anchor"):
            anchor = rule["anchor"]
            if anchor in anchors:
                errors.append(f"anchor {anchor!r} is used by both {anchors[anchor]} and {rid}")
            anchors[anchor] = rid

    for dl in state.get("deadlines", []):
        if dl.get("area") == "legal":
            extra = set(dl) - LEGAL_DEADLINE_KEYS
            if extra:
                errors.append(f"legal deadline {dl.get('id')} has forbidden sensitive keys: {sorted(extra)}")
        try:
            parse_date(dl.get("date"))
        except LHError as e:
            errors.append(f"deadline {dl.get('id')}: {e}")
    return errors


def events_for(state, rule_id):
    return [e for e in state.get("events", []) if e.get("rule_id") == rule_id]


def event_dt(state, event):
    return parse_now(state, event.get("ts"))


def consecutive_misses(events):
    count = 0
    for e in events:
        action = e.get("action")
        if action == "sent":
            count += 1
        elif action in RESPONSES:
            count = 0
    return count


def sent_today(state, events, now, deadline_id=None):
    for e in events:
        if e.get("action") != "sent":
            continue
        if deadline_id is not None and e.get("deadline_id") != deadline_id:
            continue
        try:
            if event_dt(state, e).date() == now.date():
                return True
        except LHError:
            continue
    return False


def responded_today(state, events, now):
    for e in events:
        if e.get("action") in RESPONSES:
            try:
                if event_dt(state, e).date() == now.date():
                    return True
            except LHError:
                pass
    return False


def last_sent(state, events):
    sent = []
    for e in events:
        if e.get("action") == "sent":
            try:
                sent.append(event_dt(state, e))
            except LHError:
                pass
    return max(sent) if sent else None


def backed_off(state, rule, events, now):
    misses = consecutive_misses(events)
    if misses >= 6:
        return True
    if misses < 3 or rule.get("cue", {}).get("kind") == "deadline":
        return False
    base = int(rule.get("cue", {}).get("interval_days", 1))
    gap = timedelta(days=max(1, base) * 2)
    previous = last_sent(state, events)
    return bool(previous and now - previous < gap)


def compare(op, left, right):
    return {"<": left < right, "<=": left <= right, ">": left > right, ">=": left >= right, "==": left == right}[op]


def threshold_due(state, cue, now):
    values = {}
    for rec in state.get("records", []):
        if rec.get("type") == cue.get("record_type"):
            try:
                values[parse_date(rec.get("date"))] = float(rec.get("value"))
            except (LHError, TypeError, ValueError):
                pass
    needed = int(cue.get("consecutive_days", 1))
    # Use the latest complete streak ending today or yesterday. Yesterday covers morning checks.
    for end_day in (now.date(), now.date() - timedelta(days=1)):
        days = [end_day - timedelta(days=i) for i in range(needed)]
        if all(d in values for d in days):
            if all(compare(cue.get("operator"), values[d], float(cue.get("value"))) for d in days):
                return True
    return False


def reminder_for(rule, deadline=None):
    return {
        "rule_id": rule["id"],
        "type": rule["type"],
        "area": rule["area"],
        "anchor": rule["anchor"],
        "action": rule["action"],
        "ref": rule["ref"],
        "priority": int(rule.get("priority", 50)),
        "exempt_from_daily_limit": bool(deadline),
        **({"deadline_id": deadline["id"], "deadline_date": deadline["date"], "label": deadline.get("label")} if deadline else {}),
    }


def care_items(state, now):
    """At most one proactive care line per run. Lowest priority; counts toward the daily cap."""
    today = now.date()
    sent_today_ids = set()
    for e in state.get("events", []):
        if e.get("action") == "sent":
            try:
                if event_dt(state, e).date() == today:
                    sent_today_ids.add(e.get("rule_id"))
            except LHError:
                pass
    candidates = []
    for ex in state.get("experiments", []):
        if ex.get("status", "active") != "active":
            continue
        try:
            start_d = parse_date(ex.get("start"))
            end_d = parse_date(ex.get("end"))
        except (LHError, TypeError):
            continue
        cid = f"care_exp_{ex.get('id')}"
        span = (end_d - start_d).days
        mid = start_d + timedelta(days=max(1, span // 2))
        if cid in sent_today_ids:
            continue
        if today == mid and span >= 2:
            candidates.append((0, cid, ex.get("area"), f"實驗「{ex.get('hypothesis')}」進行一半了，今天記一筆 {ex.get('record_type')} 好嗎？"))
        elif today == end_d:
            candidates.append((0, cid, ex.get("area"), f"實驗「{ex.get('hypothesis')}」今天到期，晚上用 review 看前後對照。"))
    wd = int(settings(state).get("review_weekday", 6))
    if now.weekday() == wd and "care_weekly_review" not in sent_today_ids:
        candidates.append((1, "care_weekly_review", None, "今天是一週檢討日，跑 review 然後約 5 分鐘聊聊這週。"))
    for proj in state.get("projects", []):
        if proj.get("status", "active") != "active":
            continue
        cid = f"care_proj_{proj.get('id')}"
        if cid in sent_today_ids:
            continue
        try:
            raw = proj.get("last_activity") or proj.get("start")
            age = (today - parse_date(raw)).days
        except LHError:
            continue
        if age >= 7 and age % 7 == 0:
            candidates.append((2, cid, proj.get("area"), f"「{proj.get('name', proj.get('id'))}」{age} 天沒動了，要繼續、縮小，還是先收起來？"))
    if not candidates:
        return []
    candidates.sort(key=lambda c: (c[0], c[1]))
    _, cid, area, text = candidates[0]
    return [{
        "rule_id": cid,
        "care": True,
        "type": "care",
        "area": area,
        "anchor": "",
        "action": text,
        "ref": "",
        "priority": 10,
        "exempt_from_daily_limit": False,
        "message": text,
    }]


def experiment_report(state, ex, now):
    start_d = parse_date(ex.get("start"))
    end_d = parse_date(ex.get("end"))
    baseline_days = int(ex.get("baseline_days", 7))
    rtype = ex.get("record_type")
    values = {}
    for rec in state.get("records", []):
        if rec.get("type") == rtype:
            try:
                values[parse_date(rec.get("date"))] = float(rec.get("value"))
            except (LHError, TypeError, ValueError):
                pass
    def avg_over(first, last):
        vals = [values[d] for d in sorted(values) if first <= d <= last]
        return {"n": len(vals), "avg": round(sum(vals) / len(vals), 3) if vals else None}
    baseline = avg_over(start_d - timedelta(days=baseline_days), start_d - timedelta(days=1))
    intervention_end = min(end_d, now.date())
    intervention = avg_over(start_d, intervention_end) if intervention_end >= start_d else {"n": 0, "avg": None}
    out = {
        "id": ex.get("id"),
        "hypothesis": ex.get("hypothesis"),
        "record_type": rtype,
        "start": ex.get("start"),
        "end": ex.get("end"),
        "status": ex.get("status", "active"),
        "baseline": baseline,
        "intervention": intervention,
    }
    if baseline["avg"] is not None and intervention["avg"] is not None:
        out["delta"] = round(intervention["avg"] - baseline["avg"], 3)
    return out


def due_reminders(state, now, message=None):
    if quiet_now(state, now) or muted_today(state, now):
        return []
    out = []
    for rule in state.get("rules", []):
        if not rule.get("enabled", True):
            continue
        events = events_for(state, rule["id"])
        if rule.get("cue", {}).get("kind") != "deadline" and responded_today(state, events, now) and rule.get("guard", {}).get("completed_today", True):
            continue
        if backed_off(state, rule, events, now):
            continue
        cue = rule.get("cue", {})
        kind = cue.get("kind")
        once = rule.get("guard", {}).get("once_per_day", True)
        if kind == "time_window":
            if not day_matches(cue.get("days"), state, now.date()):
                continue
            if in_span(now.time(), parse_hm(cue.get("start")), parse_hm(cue.get("end"))) and not (once and sent_today(state, events, now)):
                out.append(reminder_for(rule))
        elif kind == "threshold":
            if threshold_due(state, cue, now) and not (once and sent_today(state, events, now)):
                out.append(reminder_for(rule))
        elif kind == "message":
            text = (message or "").lower()
            if message and any(str(k).lower() in text for k in cue.get("keywords", [])):
                out.append(reminder_for(rule))
        elif kind == "deadline":
            for dl in state.get("deadlines", []):
                if dl.get("status", "open") != "open":
                    continue
                if cue.get("area") and dl.get("area") != cue.get("area"):
                    continue
                remaining = (parse_date(dl.get("date")) - now.date()).days
                if remaining in cue.get("days", []) and not sent_today(state, events, now, dl.get("id")):
                    item = reminder_for(rule, dl)
                    item["days_remaining"] = remaining
                    out.append(item)
    out.extend(care_items(state, now))
    out.sort(key=lambda r: (-r["priority"], r["rule_id"], r.get("deadline_id", "")))
    limit = settings(state).get("max_daily_reminders", 5)
    already_sent = 0
    for e in state.get("events", []):
        if e.get("action") == "sent" and not e.get("deadline_id"):
            try:
                if event_dt(state, e).date() == now.date():
                    already_sent += 1
            except LHError:
                pass
    counted = min(already_sent, limit)
    final = []
    for item in out:
        if item["exempt_from_daily_limit"]:
            final.append(item)
        elif counted < limit:
            final.append(item)
            counted += 1
    return final


def cmd_validate(args):
    state = load_state(args.state)
    errors = validate_state(state)
    if errors:
        for e in errors:
            print(e, file=sys.stderr)
        return 1
    print("OK")
    return 0


def cmd_decide(args):
    state = load_state(args.state)
    errors = validate_state(state)
    if errors:
        print("state invalid; run validate", file=sys.stderr)
        return 1
    now = parse_now(state, args.now)
    items = due_reminders(state, now, args.message)
    if args.write:
        ts = now.isoformat()
        for item in items:
            e = {"ts": ts, "rule_id": item["rule_id"], "action": "sent"}
            if "deadline_id" in item:
                e["deadline_id"] = item["deadline_id"]
            state.setdefault("events", []).append(e)
        save_state(args.state, state)
    if items:
        print(json.dumps(items, ensure_ascii=False, indent=2))
    return 0


def cmd_record(args):
    state = load_state(args.state)
    if args.status not in RESPONSES:
        raise LHError(f"status must be one of {sorted(RESPONSES)}")
    if args.rule_id not in {r.get("id") for r in state.get("rules", [])}:
        raise LHError(f"unknown rule id: {args.rule_id}")
    now = parse_now(state, args.now)
    event = {"ts": now.isoformat(), "rule_id": args.rule_id, "action": args.status}
    if args.note:
        event["note"] = args.note
    state.setdefault("events", []).append(event)
    save_state(args.state, state)
    print("OK")
    return 0


def cmd_add_record(args):
    state = load_state(args.state)
    rec = {"date": args.date or parse_now(state, args.now).date().isoformat(), "type": args.type, "value": args.value, "source": args.source}
    state.setdefault("records", []).append(rec)
    save_state(args.state, state)
    print("OK")
    return 0


def rule_stats(state, rule):
    ev = events_for(state, rule["id"])
    counts = {a: sum(1 for e in ev if e.get("action") == a) for a in EVENT_ACTIONS}
    sent = counts["sent"]
    responded = sum(counts[a] for a in RESPONSES)
    misses = consecutive_misses(ev)
    return {
        "rule_id": rule["id"],
        "area": rule.get("area"),
        "sent": sent,
        "done": counts["done"],
        "deferred": counts["deferred"],
        "skipped": counts["skipped"],
        "expired": counts["expired"],
        "response_rate": round(responded / sent, 3) if sent else None,
        "consecutive_unresponded": misses,
        "status": "auto_disabled" if misses >= 6 else ("backing_off" if misses >= 3 else "active"),
    }


def cmd_stats(args):
    state = load_state(args.state)
    print(json.dumps([rule_stats(state, r) for r in state.get("rules", [])], ensure_ascii=False, indent=2))
    return 0


def audit_findings(state, now):
    findings = []
    for p in state.get("projects", []):
        if p.get("status", "active") != "active":
            continue
        raw = p.get("last_activity") or p.get("start")
        try:
            age = (now.date() - parse_date(raw)).days
        except LHError:
            age = 999
        if age >= 14:
            findings.append({"kind": "stale_project", "id": p.get("id"), "days_inactive": age})
    rule_refs = {r.get("ref") for r in state.get("rules", []) if r.get("enabled", True)}
    for m in state.get("milestones", []):
        if m.get("status", "active") == "active" and m.get("id") not in rule_refs:
            findings.append({"kind": "milestone_without_rule", "id": m.get("id"), "area": m.get("area")})
    for r in state.get("rules", []):
        stat = rule_stats(state, r)
        if stat["status"] != "active":
            findings.append({"kind": stat["status"], "id": r["id"], "consecutive_unresponded": stat["consecutive_unresponded"]})
    cutoff = now - timedelta(days=14)
    for area in state.get("areas", []):
        if not area.get("enabled", True):
            continue
        rids = {r.get("id") for r in state.get("rules", []) if r.get("area") == area.get("id")}
        recent = False
        for e in state.get("events", []):
            if e.get("rule_id") in rids:
                try:
                    recent |= event_dt(state, e) >= cutoff
                except LHError:
                    pass
        if rids and not recent:
            findings.append({"kind": "ignored_area", "id": area.get("id")})
    for ex in state.get("experiments", []):
        if ex.get("status", "active") == "active":
            try:
                if now.date() > parse_date(ex.get("end")):
                    findings.append({"kind": "experiment_needs_evaluation", "id": ex.get("id"), "end": ex.get("end")})
            except LHError:
                pass
    return findings


def cmd_audit(args):
    state = load_state(args.state)
    now = parse_now(state, args.now)
    print(json.dumps(audit_findings(state, now), ensure_ascii=False, indent=2))
    return 0


def cmd_review(args):
    state = load_state(args.state)
    now = parse_now(state, args.now)
    upcoming = []
    for dl in state.get("deadlines", []):
        if dl.get("status", "open") == "open":
            try:
                remaining = (parse_date(dl.get("date")) - now.date()).days
            except LHError:
                continue
            if 0 <= remaining <= 14:
                upcoming.append({"id": dl.get("id"), "label": dl.get("label"), "area": dl.get("area"), "date": dl.get("date"), "days_remaining": remaining})
    digest = {
        "generated_at": now.isoformat(),
        "rules": [rule_stats(state, r) for r in state.get("rules", [])],
        "experiments": [experiment_report(state, x, now) for x in state.get("experiments", [])],
        "audit": audit_findings(state, now),
        "upcoming_deadlines": sorted(upcoming, key=lambda d: d["days_remaining"]),
    }
    print(json.dumps(digest, ensure_ascii=False, indent=2))
    return 0


def build_parser():
    p = argparse.ArgumentParser(prog="lh.py")
    sub = p.add_subparsers(dest="cmd", required=True)
    def base(name, fn):
        q = sub.add_parser(name)
        q.add_argument("state")
        q.set_defaults(fn=fn)
        return q
    base("validate", cmd_validate)
    q = base("decide", cmd_decide)
    q.add_argument("--now")
    q.add_argument("--message")
    q.add_argument("--write", action="store_true", help="append sent events for emitted reminders")
    q = base("record", cmd_record)
    q.add_argument("rule_id")
    q.add_argument("status", choices=sorted(RESPONSES))
    q.add_argument("--now")
    q.add_argument("--note")
    q = base("add-record", cmd_add_record)
    q.add_argument("type")
    q.add_argument("value", type=float)
    q.add_argument("--date")
    q.add_argument("--now")
    q.add_argument("--source", default="manual")
    q = base("stats", cmd_stats)
    q = base("audit", cmd_audit)
    q.add_argument("--now")
    q = base("review", cmd_review)
    q.add_argument("--now")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        return args.fn(args)
    except LHError as e:
        print(str(e), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
