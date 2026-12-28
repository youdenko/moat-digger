#!/usr/bin/env python3
"""
Moat Digger: score calculator and central registry (framework version 2).

Commands (one per call, no pipes needed):
  python3 moat_digger.py score <scores.json>   compute and print the score table
  python3 moat_digger.py save  <scores.json>   compute, print, store in the registry, rebuild the results page
  python3 moat_digger.py table                 print the comparison of all saved ideas, rebuild the results page
Optional on every command: --registry <folder>

Settings (environment variables):
  MOAT_DIGGER_REGISTRY   folder of the registry; default ~/moat-digger/assessments
  MOAT_DIGGER_RATE       your own hourly rate in EUR, the income you give up for every hour
                         you put into an idea; default 100, a placeholder: set your own

Registry (one folder for all your ideas):
  one <slug>.json per idea (latest scores + history) and MOAT-DIGGER.html, the results page
  (full width, built by page.py)

scores.json format (version 1 files still work: missing V11, M9, M10, M11 and gates show as not assessed):
{
  "name": "My Idea",
  "slug": "my-idea",                         optional, made from name
  "date": "2026-12-10",                      optional, today
  "project": "/abs/path/to/project",         optional
  "report": "/abs/path/to/MOAT-ASSESSMENT.md",
  "verdict": "one line, plain words",
  "pricing_model": "per_seat | usage_based | outcome_based | flat_tier | transactional | unknown",
  "framework_version": 2,
  "demand":    {"level": 0-5, "note": "what customers did, with source"},
  "economics": {"status": "pass | watch | fail | fail (plan) | unknown", "note": "gross margin etc."},
  "moat_trend": "widening | stable | narrowing (reason)",
  "status": "live | closing (reason) | killed (date) | benchmark (reason) | guest (whose idea)",   optional,
                                             default live; a guest idea (someone else's, scored at a meeting) is
                                             treated like a benchmark; only live
                                             ideas get a dig chart; a benchmark (an outside company scored for
                                             comparison) stays in the ranking and grids, not greyed,
                                             but leaves the key figures, effort and money charts
  "moat_notes": {"M1": {"failed": "where it fails", "future": "where it could still hold"}, ...},   optional,
                                             shown as a table in the idea's details
  "digs": [                                  the dig plan: one entry per Reachable change
    {"moat": "M1", "to": 5,                  or "threat": "V11", "to": 0
     "route": "concrete steps", "when": "P0 next 30 days | P1 after first payment | ...",
     "hours": 40,                            work hours; null when not estimated; 0 = covered by the dig above
     "months": 6,                            calendar months until the first proof (waiting included), or null
     "hours_basis": "why this many hours",
     "must_be_true": "assumption", "first_proof": "the first visible milestone",
     "confidence": "H | M | L", "source": "where the move is written",
     "gate": "now | first_sale"}             optional: first_sale = waits for the first paying stranger
  ],
  "revenue": {                               optional money view (assumptions, not forecasts)
    "model": "what is sold, to whom",
    "price_once": 2500, "price_month": 0,    EUR per new customer once; EUR per customer per month
    "first_sale_month": 6,                   month of the first stranger's payment (1 = next month)
    "new_per_month": 0.5,                    new customers a month after that (fractions are averages)
    "churn_month": 0.02, "margin": 0.95,     share lost a month; share of revenue left after direct costs
    "hours_per_sale": 6,                     delivery hours per new customer
    "run_hours_month": 4,                    sales, support and upkeep hours a month once selling
    "pace_hours_month": 30,                  hours a month available for the digs
    "basis": "where each number comes from", "confidence": "H | M | L"
  },
  "scenarios": [
    {"label": "Today",     "attacks": {"V1": 1, ..., "V11": 1}, "moats": {"M1": 1, ..., "M11": 0}},
    {"label": "Reachable", "moats": {...}},   attacks left out = same as the scenario before
    {"label": "Stretch",   "attacks": {...}, "moats": {...}}
  ]
}
"""
import datetime
import json
import math
import os
import re
import sys

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.environ.get("MOAT_DIGGER_REGISTRY") or os.path.join(
    os.path.expanduser("~"), "moat-digger", "assessments")
PAGE_NAME = "MOAT-DIGGER.html"
CASTLE_NAME = "moat-digger-castle.html"  # the animation the board logo links to
RUBRIC_PATH = os.path.join(SKILL_DIR, "references", "rubric.md")
FRAMEWORK = 2
STALE_DAYS = 183
DEFAULT_RATE_EUR = 100  # placeholder, not a recommendation


def _rate():
    raw = os.environ.get("MOAT_DIGGER_RATE")
    if not raw:
        return DEFAULT_RATE_EUR, False
    try:
        value = int(round(float(raw)))
    except ValueError:
        print("ERROR: MOAT_DIGGER_RATE must be a number, got %r" % raw)
        sys.exit(1)
    if value <= 0:
        print("ERROR: MOAT_DIGGER_RATE must be above zero")
        sys.exit(1)
    return value, True


RATE_EUR, _RATE_SET = _rate()
RATE_NOTE = ("EUR %d an hour, your own hourly rate (MOAT_DIGGER_RATE)" % RATE_EUR if _RATE_SET else
             "EUR %d an hour, a placeholder: set MOAT_DIGGER_RATE to your own hourly rate" % RATE_EUR)

ATTACKS = [
    ("V1", "Customer builds it"),
    ("V2", "Competitor parity"),
    ("V3", "Open source"),
    ("V4", "Platform ships it"),
    ("V5", "Agency custom build"),
    ("V6", "AI model absorbs it"),
    ("V7", "Customers go extinct"),
    ("V8", "Seats shrink"),
    ("V9", "Task disappears"),
    ("V10", "Users become AI agents"),
    ("V11", "Legal exposure"),
]
OPTIONAL_ATTACKS = {"V11"}
MOATS = [
    ("M1", "Partners and brand"),
    ("M2", "Record"),
    ("M3", "Act"),
    ("M4", "Unchecked"),
    ("M5", "Official"),
    ("M6", "Network"),
    ("M7", "Learning"),
    ("M8", "Burden"),
    ("M9", "Counter-position"),
    ("M10", "Cornered resource"),
    ("M11", "Process"),
]
OPTIONAL_MOATS = {"M9", "M10", "M11"}
TIERS = [
    (20, "Terminal / Doomed"),
    (40, "Critical Risk"),
    (60, "Vulnerable"),
    (80, "Defensible"),
    (100, "Fortress"),
]
DEMAND_LEVELS = {
    0: "opinions only",
    1: "past behaviour, no commitment",
    2: "commitment or friendly money only",
    3: "strangers paid",
    4: "repeat and retention",
    5: "pull",
}
ECON = ("pass", "watch", "fail", "fail (plan)", "unknown")


def fail(msg):
    print("ERROR: " + msg)
    sys.exit(1)


def fmt(x):
    s = "%.3f" % x
    return s.rstrip("0").rstrip(".") if "." in s else s


def half_up(x):
    return int(math.floor(x + 0.5))


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def cell(text):
    return str(text).replace("|", "/").replace("\n", " ")


def val(d, key):
    """Score or None when an optional item was not assessed."""
    return d.get(key)


def compute(attacks, moats, pricing):
    missing = []
    for key, _ in ATTACKS:
        v = attacks.get(key)
        if v is None and key in OPTIONAL_ATTACKS:
            missing.append(key)
            continue
        if v not in (0, 1, 2):
            fail("%s must be 0, 1 or 2 (got %r)" % (key, v))
    for key, _ in MOATS:
        m = moats.get(key)
        if m is None and key in OPTIONAL_MOATS:
            missing.append(key)
            continue
        if not isinstance(m, int) or not 0 <= m <= 10:
            fail("%s must be an integer 0-10 (got %r)" % (key, m))
    v = {k: (attacks.get(k) or 0) for k, _ in ATTACKS}
    m = [moats.get(k) or 0 for k, _ in MOATS]
    best8 = sorted(m, reverse=True)[:8]
    moat_sum = sum(best8)
    base = moat_sum / 80.0 * 70.0
    bonus = min(20.0, sum(max(0.0, (x - 6) * 3.5) for x in m))
    supply = sum(v[k] for k in ("V1", "V2", "V3", "V4", "V5", "V6"))
    demand = sum(v[k] for k in ("V7", "V8", "V9", "V10"))
    legal = v["V11"]
    penalty = supply * 1.0 + (demand + legal) * 3.5
    raw = base + bonus - penalty
    score = max(0, min(100, half_up(raw)))
    kill = v["V7"] == 2 or v["V9"] == 2
    seat = v["V8"] == 2 and v["V10"] == 2 and pricing == "per_seat"
    legal_cap = legal == 2
    platform = v["V4"] == 2
    caps = []
    if kill:
        score = min(score, 20)
        caps.append("kill-switch (customers or task disappearing): capped at 20")
    # Other caps are listed only when they actually lower the score.
    for active, top, text in (
        (seat, 35, "seat collapse with per-seat pricing: capped at 35"),
        (legal_cap, 40, "legal exposure V11 = 2: capped at 40"),
        (platform, 60, "platform ships it V4 = 2: capped at 60"),
    ):
        if active and score > top:
            score = top
            caps.append(text)
    tier = next(name for top, name in TIERS if score <= top)
    if kill:
        tier = "Terminal / Doomed (pivot customer group)"
    elif score <= 20 and moat_sum <= 24 and not any(x >= 7 for x in m):
        tier = "Terminal / Doomed band (no moats yet; no kill-switch)"
    elif score <= 20:
        tier = "Terminal / Doomed band (threats outweigh moats; no kill-switch)"
    return {
        "supply": supply,
        "demand": demand,
        "legal": None if "V11" in missing else legal,
        "moat_sum": moat_sum,
        "base": round(base, 3),
        "bonus": round(bonus, 3),
        "penalty": round(penalty, 3),
        "raw": round(raw, 3),
        "score": score,
        "tier": tier,
        "kill_switch": kill,
        "seat_cap": seat,
        "caps": caps,
        "dominant_moats": sum(1 for x in m if x >= 7),
        "not_assessed": missing,
    }


MOAT_KEYS = [k for k, _ in MOATS]
ATTACK_KEYS = [k for k, _ in ATTACKS]


def check_digs(data):
    for i, dg in enumerate(data.get("digs") or []):
        target = dg.get("moat") or dg.get("threat")
        if dg.get("moat") not in MOAT_KEYS and dg.get("threat") not in ATTACK_KEYS:
            fail("dig %d needs \"moat\": M1-M11 or \"threat\": V1-V11" % (i + 1))
        top = 10 if dg.get("moat") else 2
        if not isinstance(dg.get("to"), int) or not 0 <= dg["to"] <= top:
            fail("dig %d (%s): \"to\" must be an integer 0-%d" % (i + 1, target, top))
        if not dg.get("route"):
            fail("dig %d (%s): \"route\" is missing" % (i + 1, target))
        if dg.get("confidence") not in ("H", "M", "L"):
            fail("dig %d (%s): \"confidence\" must be H, M or L" % (i + 1, target))
        for field in ("hours", "months"):
            h = dg.get(field)
            if h is not None and (not isinstance(h, int) or h < 0):
                fail("dig %d (%s): \"%s\" must be a whole number or null" % (i + 1, target, field))
        if dg.get("gate", "now") not in ("now", "first_sale"):
            fail("dig %d (%s): \"gate\" must be \"now\" or \"first_sale\"" % (i + 1, target))


def backed(data):
    """Reachable recomputed with only the changes a dig plan backs.

    A moat rises above Today only as far as a dig takes it (never above the Reachable claim);
    a threat falls below Today only as far as a dig takes it. Returns None without digs."""
    digs = data.get("digs")
    if not digs:
        return None
    scs = data["scenarios"]
    today = pick(scs, "today", 0)
    reach = pick(scs, "reachable", None)
    if reach is None or reach is today:
        return None
    moats, attacks, unbacked = {}, {}, []
    for k in MOAT_KEYS:
        t, r = today["moats"].get(k), reach["moats"].get(k)
        if t is None or r is None:
            moats[k] = r
            continue
        dg = [d["to"] for d in digs if d.get("moat") == k]
        value = min(r, max([t] + dg)) if r > t else r
        moats[k] = value
        if value < r:
            unbacked.append("%s %d->%d (backed to %d)" % (k, t, r, value))
    for k in ATTACK_KEYS:
        t, r = today["attacks"].get(k), reach["attacks"].get(k)
        if t is None or r is None:
            attacks[k] = r
            continue
        dg = [d["to"] for d in digs if d.get("threat") == k]
        value = max(r, min([t] + dg)) if r < t else r
        attacks[k] = value
        if value > r:
            unbacked.append("%s %d->%d (backed to %d)" % (k, t, r, value))
    hours = [d.get("hours") for d in digs]
    return {
        "result": compute(attacks, moats, data.get("pricing_model", "unknown")),
        "moats": moats,
        "attacks": attacks,
        "unbacked": unbacked,
        "hours": None if any(h is None for h in hours) else sum(hours),
        "hours_known": sum(h for h in hours if h is not None),
    }


def dig_label(d, today):
    if d.get("moat"):
        k, name, now = d["moat"], dict(MOATS)[d["moat"]], today["moats"].get(d["moat"])
    else:
        k, name, now = d["threat"], dict(ATTACKS)[d["threat"]], today["attacks"].get(d["threat"])
    return "%s %s %s -> %d" % (k, name, "-" if now is None else now, d["to"])


def dig_curve(data):
    """Score after each dig, in plan order, with the hours added up. The last point equals
    Reachable backed. Expected losses in the Reachable column (a moat down, a threat up) are
    applied at the start, because they happen whether or not anyone digs. A dig with 0 hours
    is part of the move above it and shares its step."""
    digs = data.get("digs") or []
    scs = data["scenarios"]
    today = pick(scs, "today", 0)
    reach = pick(scs, "reachable", None)
    if not digs or reach is None or reach is today:
        return None
    pricing = data.get("pricing_model", "unknown")
    moats, attacks = {}, {}
    for k in MOAT_KEYS:
        t, r = today["moats"].get(k), reach["moats"].get(k)
        moats[k] = r if t is None or r is None or r < t else t
    for k in ATTACK_KEYS:
        t, r = today["attacks"].get(k), reach["attacks"].get(k)
        attacks[k] = r if t is None or r is None or r > t else t
    res = compute(attacks, moats, pricing)
    points = [{"step": 0, "cum_hours": 0, "score": res["score"], "raw": res["raw"]}]
    cum = 0
    for d in digs:
        if d.get("moat"):
            k = d["moat"]
            t, r = today["moats"].get(k), reach["moats"].get(k)
            if t is not None and r is not None and r > t:
                moats[k] = max(moats[k], min(r, d["to"]))
        else:
            k = d["threat"]
            t, r = today["attacks"].get(k), reach["attacks"].get(k)
            if t is not None and r is not None and r < t:
                attacks[k] = min(attacks[k], max(r, d["to"]))
        res = compute(attacks, moats, pricing)
        h = d.get("hours")
        cum += h or 0
        label = dig_label(d, today)
        if h == 0 and len(points) > 1:
            p = points[-1]
            p["labels"].append(label)
            p["score"], p["raw"] = res["score"], res["raw"]
            continue
        points.append({"step": len(points), "hours": h or 0, "estimated": h is not None, "cum_hours": cum,
                       "score": res["score"], "raw": res["raw"], "labels": [label], "months": d.get("months"),
                       "first_proof": d.get("first_proof", ""), "when": d.get("when", ""),
                       "confidence": d["confidence"]})
    return points


HORIZON = 36  # months shown in the money view


def cash_curve(data, rate=RATE_EUR, new_per_month=None):
    """Money view, month by month: gross profit from sales minus the hours put in, at the
    consulting rate (the income given up). Hours already spent are not counted. Digs run in plan
    order at "pace_hours_month"; a dig with "gate": "first_sale" waits for the first sale."""
    rv = data.get("revenue")
    if not rv:
        return None
    first = rv["first_sale_month"]
    new_rate = rv["new_per_month"] if new_per_month is None else new_per_month
    pace = max(1, rv.get("pace_hours_month", 30))
    queue = [[d.get("hours") or 0, d.get("gate") == "first_sale"] for d in data.get("digs") or []]
    customers, cum, months = 0.0, 0.0, []
    for m in range(1, HORIZON + 1):
        budget, dig_hours = pace, 0.0
        while queue and budget > 0:
            left, waits = queue[0]
            if waits and m < first:
                break
            used = min(left, budget)
            queue[0][0] -= used
            budget -= used
            dig_hours += used
            if queue[0][0] <= 0:
                queue.pop(0)
        new = 0.0
        if m == first:
            new = 1.0
        elif m > first:
            new = new_rate
        customers = customers * (1 - rv.get("churn_month", 0)) + new
        revenue = new * rv.get("price_once", 0) + customers * rv.get("price_month", 0)
        run = (rv.get("run_hours_month", 0) if m >= first else 0) + new * rv.get("hours_per_sale", 0)
        cost = (dig_hours + run) * rate
        cum += revenue * rv.get("margin", 1.0) - cost
        months.append({"month": m, "revenue": revenue, "cost": cost, "dig_hours": dig_hours, "run_hours": run,
                       "customers": customers, "cum": cum})
    low = min(x["cum"] for x in months)
    breakeven = 0  # 0 = never below zero
    if low < 0:
        lowest = next(x["month"] for x in months if x["cum"] == low)
        breakeven = next((x["month"] for x in months if x["month"] > lowest and x["cum"] >= 0), None)
    return {"months": months, "breakeven": breakeven, "lowest": low, "end": cum}


def needed_sales(data, by_month=24, rate=RATE_EUR):
    """New customers a month needed to break even by month by_month, or None above 20."""
    if not data.get("revenue"):
        return None
    lo, hi = 0.0, 20.0
    c = cash_curve(data, rate, hi)
    if c["months"][by_month - 1]["cum"] < 0:
        return None
    for _ in range(40):
        mid = (lo + hi) / 2
        if cash_curve(data, rate, mid)["months"][by_month - 1]["cum"] >= 0:
            hi = mid
        else:
            lo = mid
    return hi


def check_revenue(data):
    rv = data.get("revenue")
    if not rv:
        return
    for k in ("first_sale_month", "new_per_month", "margin", "basis", "confidence"):
        if k not in rv:
            fail("revenue needs \"%s\"" % k)
    if not isinstance(rv["first_sale_month"], int) or not 1 <= rv["first_sale_month"] <= HORIZON:
        fail("revenue.first_sale_month must be a whole month 1-%d" % HORIZON)
    if not 0 <= rv["margin"] <= 1 or not 0 <= rv.get("churn_month", 0) <= 1:
        fail("revenue.margin and revenue.churn_month are shares between 0 and 1")


def check_gates(data):
    d = data.get("demand")
    if d is not None:
        if not isinstance(d, dict) or d.get("level") not in DEMAND_LEVELS:
            fail("demand must be {\"level\": 0-5, \"note\": \"...\"}")
    e = data.get("economics")
    if e is not None:
        if not isinstance(e, dict) or e.get("status") not in ECON:
            fail("economics status must be one of: " + ", ".join(ECON))


def load_input(path):
    if not os.path.isfile(path):
        fail("file not found: " + path)
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not data.get("name"):
        fail("'name' is missing")
    scenarios = data.get("scenarios") or []
    if not scenarios:
        fail("'scenarios' is empty")
    check_gates(data)
    check_digs(data)
    check_revenue(data)
    pricing = data.get("pricing_model", "unknown")
    prev_attacks = None
    for i, sc in enumerate(scenarios):
        sc.setdefault("label", "Scenario %d" % (i + 1))
        if "attacks" not in sc:
            if prev_attacks is None:
                fail("first scenario needs 'attacks'")
            sc["attacks"] = dict(prev_attacks)
        if "moats" not in sc:
            fail("scenario '%s' needs 'moats'" % sc["label"])
        prev_attacks = sc["attacks"]
        sc["result"] = compute(sc["attacks"], sc["moats"], pricing)
    data.setdefault("slug", slugify(data["name"]))
    data.setdefault("date", datetime.date.today().isoformat())
    data.setdefault("framework_version", 1)
    return data


def pick(scs, label, fallback_index):
    for sc in scs:
        if sc["label"].strip().lower() == label:
            return sc
    if fallback_index is not None and len(scs) > fallback_index:
        return scs[fallback_index]
    return None


def demand_text(data):
    d = data.get("demand")
    if not d:
        return "not assessed"
    return "%d (%s)" % (d["level"], DEMAND_LEVELS[d["level"]])


def econ_text(data):
    e = data.get("economics")
    return e["status"] if e else "not assessed"


def overall(data):
    """Overall verdict: the weakest gate decides (rubric, 'Overall verdict')."""
    t = pick(data["scenarios"], "today", 0)
    r = t["result"]
    blocks = []
    if r["kill_switch"]:
        blocks.append("pivot the customer group (kill-switch)")
    if t["attacks"].get("V11") == 2:
        blocks.append("fix the legal set-up (V11 = 2)")
    d = data.get("demand")
    if d and d["level"] <= 2:
        blocks.append("prove demand: no stranger has paid yet (level %d)" % d["level"])
    e = data.get("economics")
    if e and e["status"].startswith("fail"):
        blocks.append("fix unit economics (%s)" % e["status"])
    if blocks:
        return "Blocked: " + "; ".join(blocks)
    notes = []
    if not d:
        notes.append("demand not assessed")
    if not e:
        notes.append("economics not assessed")
    elif e["status"] in ("watch", "unknown"):
        notes.append("economics " + e["status"])
    if r["legal"] is None:
        notes.append("legal not assessed")
    elif r["legal"] == 1:
        notes.append("legal grey zone")
    return r["tier"] + ("; watch: " + ", ".join(notes) if notes else "")


def score_table(data):
    scs = data["scenarios"]
    lines = []
    lines.append("Moat Digger scores for %s (%s, framework version %s)" % (
        data["name"], data["date"], data.get("framework_version", 1)))
    lines.append("")
    lines.append("| | " + " | ".join(sc["label"] for sc in scs) + " |")
    lines.append("|---|" + "---|" * len(scs))

    def legal(r):
        return "not assessed" if r["legal"] is None else str(r["legal"])

    rows = [
        ("Threats, supply side V1-V6 (of 12)", lambda r: str(r["supply"])),
        ("Threats, demand side V7-V10 (of 8)", lambda r: str(r["demand"])),
        ("Legal exposure V11 (of 2)", legal),
        ("Moat sum, best 8 of 11 (of 80)", lambda r: str(r["moat_sum"])),
        ("Base moat score (sum / 80 x 70)", lambda r: fmt(r["base"])),
        ("Bonus for moats above 6", lambda r: fmt(r["bonus"])),
        ("Penalty (supply x 1 + (demand + legal) x 3.5)", lambda r: fmt(r["penalty"])),
        ("Raw result", lambda r: fmt(r["raw"])),
        ("**Score (0-100)**", lambda r: "**%d**" % r["score"]),
        ("Tier", lambda r: r["tier"]),
        ("Moats at 7 or more", lambda r: str(r["dominant_moats"])),
        ("Caps applied", lambda r: "; ".join(r["caps"]) or "none"),
        ("Not assessed", lambda r: ", ".join(r["not_assessed"]) or "none"),
    ]
    for label, get in rows:
        lines.append("| %s | %s |" % (label, " | ".join(get(sc["result"]) for sc in scs)))
    lines.append("")
    lines.append("| Gate | Result |")
    lines.append("|---|---|")
    lines.append("| Demand evidence (0-5) | %s |" % cell(demand_text(data)))
    lines.append("| Economics | %s |" % cell(econ_text(data)))
    lines.append("| Moat trend | %s |" % cell(data.get("moat_trend", "not assessed")))
    lines.append("| **Overall verdict** | **%s** |" % cell(overall(data)))
    lines.extend(dig_table(data))
    if any(sc["result"]["score"] <= 20 and not sc["result"]["kill_switch"] for sc in scs):
        lines.append("")
        lines.append("Note: a score of 20 or less without a kill-switch means weak moats or heavy threats, not a dying market.")
    return "\n".join(lines)


def dig_table(data):
    digs = data.get("digs") or []
    lines = ["", "**Dig plan** (what has to be done for each Reachable change)", ""]
    if not digs:
        lines.append("No dig plan: the Reachable score is a claim without a route.")
        return lines
    today = pick(data["scenarios"], "today", 0)
    lines.append("| Target | Today -> to | Route | When | Hours | Months to proof | Must be true | First proof | Confidence |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for d in digs:
        if d.get("moat"):
            key, name, now = d["moat"], dict(MOATS)[d["moat"]], today["moats"].get(d["moat"])
        else:
            key, name, now = d["threat"], dict(ATTACKS)[d["threat"]], today["attacks"].get(d["threat"])
        lines.append("| %s %s | %s -> %d | %s | %s | %s | %s | %s | %s | %s |" % (
            key, name, "-" if now is None else now, d["to"], cell(d["route"]), cell(d.get("when", "")),
            "not estimated" if d.get("hours") is None else d["hours"],
            "-" if d.get("months") is None else d["months"], cell(d.get("must_be_true", "")),
            cell(d.get("first_proof", "")), d["confidence"]))
    b = backed(data)
    reach = pick(data["scenarios"], "reachable", None)
    if b and reach:
        lines.append("")
        lines.append("Reachable as claimed: **%d**. Reachable backed by this dig plan: **%d** (%s)." % (
            reach["result"]["score"], b["result"]["score"], b["result"]["tier"]))
        lines.append("Changes without a dig: %s." % ("; ".join(b["unbacked"]) or "none"))
        lines.append("Hours: %s." % ("%d in all, EUR {:,} at EUR %d an hour".format(b["hours"] * RATE_EUR) % (
            b["hours"], RATE_EUR) if b["hours"] is not None else
            "not estimated for every dig (%d known)" % b["hours_known"]))
    cash = cash_curve(data)
    if cash:
        be = cash["breakeven"]
        lines.append("Money view (assumed revenue, hours at EUR %d): %s; lowest point EUR {:,}; after %d months EUR {:,}.".format(
            int(round(cash["lowest"])), int(round(cash["end"]))) % (
            RATE_EUR, "never below zero" if be == 0 else ("no break-even in %d months" % HORIZON if be is None
                                                         else "break-even in month %d" % be), HORIZON))
    return lines


def summary(data):
    scs = data["scenarios"]
    out = {"date": data["date"], "framework": data.get("framework_version", 1)}
    for label, idx in (("today", 0), ("reachable", None), ("stretch", None)):
        sc = pick(scs, label, idx)
        out[label] = sc["result"]["score"] if sc else None
    b = backed(data)
    out["backed"] = b["result"]["score"] if b else None
    return out


def same_scores(a, b):
    return all(a.get(k) == b.get(k) for k in ("today", "reachable", "stretch"))


def save(data, registry):
    os.makedirs(registry, exist_ok=True)
    path = os.path.join(registry, data["slug"] + ".json")
    history = []
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            old = json.load(f)
        history = old.get("history", [])
        old.setdefault("framework_version", 1)
        for sc in old.get("scenarios", []):
            sc["result"] = compute(sc["attacks"], sc["moats"], old.get("pricing_model", "unknown"))
        old_summary = summary(old)
        if not same_scores(old_summary, summary(data)) or old_summary["framework"] != data.get("framework_version", 1):
            history.append(old_summary)
    data["history"] = history
    data["summary"] = summary(data)
    data["saved"] = datetime.datetime.now().isoformat(timespec="minutes")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    return path


def load_registry(registry):
    items = []
    if not os.path.isdir(registry):
        return items
    for fn in sorted(os.listdir(registry)):
        if fn.endswith(".json"):
            with open(os.path.join(registry, fn), encoding="utf-8") as f:
                d = json.load(f)
            d.setdefault("framework_version", 1)
            for sc in d.get("scenarios", []):
                sc["result"] = compute(sc["attacks"], sc["moats"], d.get("pricing_model", "unknown"))
            items.append(d)
    return items


def stale(date_text):
    try:
        d = datetime.date.fromisoformat(date_text)
    except (TypeError, ValueError):
        return False
    return (datetime.date.today() - d).days > STALE_DAYS


def comparison(registry):
    items = load_registry(registry)
    today = datetime.date.today().isoformat()
    lines = ["# Moat Digger: all assessed ideas", ""]
    lines.append("Rebuilt %s by the moat-digger skill from the JSON files in this folder. "
                 "Score = post-AI moat score, 0-100 (formula from the specification plus version 2 additions; "
                 "strict: zero threats plus two moats at 8 scores only 44). The overall verdict is decided by the "
                 "weakest gate: demand, economics, legal, then the score." % today)
    lines.append("")
    if not items:
        lines.append("No ideas saved yet.")
        return "\n".join(lines)

    def key(d):
        s = summary(d)
        head = s["backed"] if s["backed"] is not None else (s["reachable"] or 0)
        return (-head, -(s["reachable"] or 0), -(s["today"] or 0), d["name"].lower())

    items.sort(key=key)

    def num(x):
        return "-" if x is None else str(x)

    lines.append("## Overview (ranked by Reachable backed by a dig plan)")
    lines.append("")
    lines.append("Reachable backed = the 12-24 month score counting only changes with a dig plan (route, "
                 "timing, what must be true). Claimed = the assessor's Reachable column.")
    lines.append("")
    lines.append("| Idea | Assessed | **Reachable backed** | Reachable claimed | Today | Stretch | Reachable moats at 7+ | Demand (0-5) | Economics | Legal V11 | Overall verdict (today's gates) | High threats today |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for d in items:
        s = summary(d)
        t = pick(d["scenarios"], "today", 0)
        r = t["result"]
        rc = pick(d["scenarios"], "reachable", None)
        deep = ", ".join("%s %s %d" % (k, n, rc["moats"].get(k)) for k, n in MOATS
                         if rc and (rc["moats"].get(k) or 0) >= 7) or "none"
        threats = ", ".join("%s %s" % (k, n) for k, n in ATTACKS if t["attacks"].get(k) == 2) or "none"
        date = d["date"] + (" (stale)" if stale(d["date"]) else "")
        dm = d.get("demand")
        lines.append("| %s | %s | **%s** | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            cell(d["name"]), date, num(s["backed"]), num(s["reachable"]), num(s["today"]),
            num(s["stretch"]), deep, "-" if not dm else str(dm["level"]), econ_text(d) if d.get("economics") else "-",
            "-" if r["legal"] is None else str(r["legal"]), cell(overall(d)), threats))
    lines.append("")
    lines.append("Verdicts per idea:")
    lines.append("")
    for d in items:
        lines.append("- %s: %s" % (d["name"], d.get("verdict", "")))
    lines.append("")
    lines.append("## Moats today (0-10; - = not assessed)")
    lines.append("")
    lines.append("| Idea | " + " | ".join("%s %s" % (k, n) for k, n in MOATS) + " | Best 8 |")
    lines.append("|---|" + "---|" * (len(MOATS) + 1))
    for d in items:
        t = pick(d["scenarios"], "today", 0)
        lines.append("| %s | %s | %d |" % (cell(d["name"]), " | ".join(num(t["moats"].get(k)) for k, _ in MOATS),
                                            t["result"]["moat_sum"]))
    lines.append("")
    lines.append("## Threats today (0 = immune, 2 = high; - = not assessed)")
    lines.append("")
    lines.append("| Idea | " + " | ".join("%s %s" % (k, n) for k, n in ATTACKS) + " | Supply | Demand |")
    lines.append("|---|" + "---|" * (len(ATTACKS) + 2))
    for d in items:
        t = pick(d["scenarios"], "today", 0)
        lines.append("| %s | %s | %d | %d |" % (cell(d["name"]), " | ".join(num(t["attacks"].get(k)) for k, _ in ATTACKS),
                                                 t["result"]["supply"], t["result"]["demand"]))
    lines.append("")
    lines.append("## Gates (notes)")
    lines.append("")
    lines.append("| Idea | Demand evidence | Economics | Moat trend |")
    lines.append("|---|---|---|---|")
    for d in items:
        dm = d.get("demand") or {}
        ec = d.get("economics") or {}
        lines.append("| %s | %s | %s | %s |" % (
            cell(d["name"]),
            cell("%s: %s" % (demand_text(d), dm.get("note", ""))) if dm else "not assessed",
            cell("%s: %s" % (ec["status"], ec.get("note", ""))) if ec else "not assessed",
            cell(d.get("moat_trend", "not assessed"))))
    lines.append("")
    lines.append("## Dig plans")
    lines.append("")
    for d in items:
        digs = d.get("digs") or []
        b = backed(d)
        lines.append("### %s" % d["name"])
        if not digs:
            lines.append("No dig plan yet.")
            lines.append("")
            continue
        t = pick(d["scenarios"], "today", 0)
        for dg in digs:
            k = dg.get("moat") or dg.get("threat")
            now = t["moats"].get(k) if dg.get("moat") else t["attacks"].get(k)
            lines.append("- %s %s -> %d (%s, confidence %s): %s" % (
                k, "-" if now is None else now, dg["to"], dg.get("when", "timing not set"), dg["confidence"],
                cell(dg["route"])))
        if b:
            lines.append("- Changes without a dig: %s" % ("; ".join(b["unbacked"]) or "none"))
        lines.append("")
    lines.append("## Reports and history")
    lines.append("")
    for d in items:
        hist = d.get("history", [])
        h = ""
        if hist:
            h = " Earlier: " + "; ".join("%s (version %s) today %s, reachable %s, stretch %s" % (
                x.get("date"), x.get("framework", 1), num(x.get("today")), num(x.get("reachable")),
                num(x.get("stretch"))) for x in hist) + "."
        lines.append("- %s: %s%s" % (d["name"], d.get("report") or d.get("project") or "no report path", h))
    return "\n".join(lines)


def page_data(items):
    ideas = []
    for d in items:
        s = summary(d)
        scs = d["scenarios"]
        t = pick(scs, "today", 0)
        rc = pick(scs, "reachable", None)
        st = pick(scs, "stretch", None)
        b = backed(d)
        dm = d.get("demand") or {}
        ec = d.get("economics") or {}
        status = d.get("status", "live")
        raw_digs = d.get("digs") or []
        hours = [dg.get("hours") for dg in raw_digs]
        cash = cash_curve(d)
        ideas.append({
            "name": d["name"], "slug": d["slug"], "assessed": d["date"], "stale": stale(d["date"]),
            "status": status,
            "live": not status.lower().startswith(("closing", "closed", "killed", "benchmark", "guest")),
            "benchmark": status.lower().startswith(("benchmark", "guest")), "moat_notes": d.get("moat_notes") or {},
            "today": s["today"], "backed": s["backed"], "claimed": s["reachable"], "stretch": s["stretch"],
            "demand": dm.get("level"), "demand_text": DEMAND_LEVELS.get(dm.get("level"), "not assessed"),
            "demand_note": dm.get("note", ""), "economics": ec.get("status"), "economics_note": ec.get("note", ""),
            "legal": t["result"]["legal"], "verdict": overall(d), "trend": d.get("moat_trend", ""),
            "moats": [{"key": k, "name": n, "today": t["moats"].get(k),
                       "backed": b["moats"].get(k) if b else None,
                       "claimed": rc["moats"].get(k) if rc else None,
                       "stretch": st["moats"].get(k) if st else None} for k, n in MOATS],
            "threats": [{"key": k, "name": n, "today": t["attacks"].get(k),
                         "backed": b["attacks"].get(k) if b else None} for k, n in ATTACKS],
            "points": dig_curve(d),
            "digs": [{"label": dig_label(dg, t), "route": dg["route"], "when": dg.get("when", ""),
                      "hours": dg.get("hours"), "months": dg.get("months"), "must_be_true": dg.get("must_be_true", ""),
                      "first_proof": dg.get("first_proof", ""), "confidence": dg["confidence"],
                      "basis": dg.get("hours_basis", "")} for dg in raw_digs],
            "unbacked": b["unbacked"] if b else [],
            "hours": sum(h for h in hours if h is not None) if raw_digs else None,
            "unestimated": sum(1 for h in hours if h is None),
            "revenue": d.get("revenue"), "cash": cash, "needed": needed_sales(d) if cash else None,
            "report": d.get("report") or "", "history": d.get("history", []),
        })

    def key(i):
        head = i["backed"] if i["backed"] is not None else (i["claimed"] or 0)
        return (0 if i["live"] or i["benchmark"] else 1, -head, -(i["claimed"] or 0), i["name"].lower())

    ideas.sort(key=key)
    return ideas


def write_page(registry):
    import page  # same folder as this script
    items = load_registry(registry)
    data = {"ideas": page_data(items), "rate": RATE_EUR, "rate_note": RATE_NOTE, "horizon": HORIZON,
            "built": datetime.datetime.now().strftime("%d %b %Y, %H:%M"), "tiers": TIERS,
            "moats": MOATS, "attacks": ATTACKS, "rubric": RUBRIC_PATH}
    os.makedirs(registry, exist_ok=True)
    path = os.path.join(registry, PAGE_NAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(page.render(data))
    castle = os.path.join(SKILL_DIR, "assets", CASTLE_NAME)
    if os.path.isfile(castle):
        with open(castle, encoding="utf-8") as f:
            text = f.read().replace("{{LOGO}}", page.logo_svg(34)).replace("{{FAVICON}}", page.FAVICON)
        with open(os.path.join(registry, CASTLE_NAME), "w", encoding="utf-8") as f:
            f.write(text)
    return path


def main(argv):
    registry = REGISTRY
    if "--registry" in argv:
        i = argv.index("--registry")
        if i + 1 >= len(argv):
            fail("--registry needs a folder")
        registry = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if len(argv) < 2 or argv[1] not in ("score", "save", "table"):
        print(__doc__)
        sys.exit(1)
    cmd = argv[1]
    if cmd in ("score", "save"):
        if len(argv) < 3:
            fail("give the path to scores.json")
        data = load_input(argv[2])
        print(score_table(data))
        if cmd == "save":
            path = save(data, registry)
            ppath = write_page(registry)
            print("")
            print("Saved: " + path)
            print("Results page rebuilt: " + ppath)
    else:
        print(comparison(registry))
        print("")
        print("Results page rebuilt: " + write_page(registry))


if __name__ == "__main__":
    main(sys.argv)
