#!/usr/bin/env python3
"""Tests for tools/kpi.py and tools/build_dashboard.py on FICTIONAL data (expected values worked out by hand).

Run: python3 tests/run_tests.py
"""
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import kpi  # noqa: E402
import build_dashboard  # noqa: E402

F = ROOT / "tests/fictional"
failures = []


def check(name, got, want):
    ok = (abs(got - want) < 1e-6) if isinstance(want, float) and got is not None else got == want
    print(("PASS " if ok else "FAIL ") + f"{name}: got {got!r}, want {want!r}")
    if not ok:
        failures.append(name)


def engine():
    snap = json.loads((F / "snapshot_FICTIONAL.json").read_text(encoding="utf-8"))
    return kpi.Engine(snap, kpi.read_csv(F / "targets_FICTIONAL.csv"), kpi.read_csv(F / "actuals_FICTIONAL.csv"),
                      kpi.read_csv(F / "queue_FICTIONAL.csv"), kpi.read_csv(ROOT / "process/stage_map.csv"))


E = engine()
S = E.summary()

# --- helpers
check("period year", kpi.period_bounds("2027"), (date(2027, 1, 1), date(2027, 12, 31)))
check("period quarter", kpi.period_bounds("2027-Q1"), (date(2027, 1, 1), date(2027, 3, 31)))
check("period month feb", kpi.period_bounds("2027-02"), (date(2027, 2, 1), date(2027, 2, 28)))
check("current periods", S["periods"], {"month": "2027-03", "quarter": "2027-Q1", "year": "2027"})

# --- vertical classification (keyword rules + explicit property)
v = {x["id"]: x["v"] for x in E.deals}
check("classify agri keyword", v["D1"], "agriculture")
check("classify grower keyword", v["D6"], "agriculture")
check("classify cosmetics keyword", v["C1"], "cosmetics")
check("classify skin keyword", v["C3"], "cosmetics")
check("classify food keyword", v["F1"], "food")
check("classify other", v["O1"], "other")
check("classify explicit property", v["C2"], "cosmetics")
check("classify Turkish fold", kpi.classify_vertical({"name": "ÇİFTÇİ Gübre"}), "agriculture")

# --- agriculture KPIs, year to date
a = S["kpis"]["agriculture"]["year"]
check("agri revenue YTD", a["revenue_usd"], 30000.0)
check("agri new customers YTD", a["new_customers"], 1)
check("agri repeat revenue YTD", a["repeat_revenue_usd"], 18000.0)
check("agri new qualified opps YTD", a["new_qualified_opps"], 5)
check("agri active opps", a["active_opps"], 5)
check("agri quotations YTD", a["quotations"], 1)
check("agri samples YTD", a["samples"], 2)
check("agri orders YTD", a["orders"], 2)
check("agri conversion YTD", a["conversion_rate"], 0.6667)
check("agri AOV YTD", a["aov_usd"], 10000.0)
check("agri pipeline raw", a["pipeline_value"], 1300000.0)
check("agri pipeline weighted", a["pipeline_weighted"], 680000.0)
check("agri open without amount", a["open_without_amount"], 3)
m = S["kpis"]["agriculture"]["month"]
check("agri revenue March", m["revenue_usd"], 4000.0)
check("agri repeat revenue March (customer first invoiced in Jan)", m["repeat_revenue_usd"], 4000.0)
check("agri samples March", m["samples"], 0)

# --- cosmetics + total
c = S["kpis"]["cosmetics"]["year"]
check("cosm revenue YTD", c["revenue_usd"], 5000.0)
check("cosm conversion YTD", c["conversion_rate"], 0.5)
check("cosm pipeline weighted", c["pipeline_weighted"], 105000.0)
check("total revenue YTD", S["kpis"]["total"]["year"]["revenue_usd"], 35000.0)
check("food active opps", S["kpis"]["food"]["year"]["active_opps"], 1)

# --- funnel
check("total funnel", S["funnel"]["total"],
      {"lead_qualified": 3, "discovery": 1, "sample_sent": 1, "trial": 2, "proposal": 2, "won": 3, "lost": 2})
check("unclassified open deals", S["unclassified_open_deals"], 1)

# --- targets vs actual (2027-03-15: day 74 of 365, day 74 of 90 in Q1, day 15 of 31 in March)
t = {r["id"]: r for r in S["targets"]}
check("target rows in current periods only (FT-8 ignored)", sorted(t), ["FT-1", "FT-2", "FT-3", "FT-4", "FT-5", "FT-6", "FT-7"])
check("FT-1 agri year expected", t["FT-1"]["expected_to_date"], round(300000 * 74 / 365, 2))
check("FT-1 agri year verdict", t["FT-1"]["verdict"], "behind")
check("FT-2 agri Q1 verdict", t["FT-2"]["verdict"], "on track")
check("FT-3 agri March samples verdict", t["FT-3"]["verdict"], "behind")
check("FT-4 cosm year verdict", t["FT-4"]["verdict"], "behind")
check("FT-5 cosm Q1 new customers verdict", t["FT-5"]["verdict"], "on track")
check("FT-6 total year verdict", t["FT-6"]["verdict"], "at risk")
check("FT-7 proposed row never judged", t["FT-7"]["verdict"], "not approved")

# --- actions
od = S["overdue"]
check("overdue count", len(od), 4)
check("overdue kinds", sorted(o["kind"] for o in od),
      ["close date passed", "next action overdue", "no next action", "task overdue"])
check("stale deals", [s["deal"] for s in S["stale"]], ["Fictional Distributor G – discovery", "Fictional Distributor C – sample"])
check("top opportunity", S["top_opportunities"][0]["deal"], "Fictional Agri Producer A – AlgaTrio raw material")
check("pending approvals", [p["id"] for p in S["pending_approvals"]], ["SAL-E-902", "SAL-Q-903"])
check("recommendations count", len(S["recommendations"]), 9)
check("first recommendation is P1", S["recommendations"][0]["priority"], 1)

# --- dashboard renders, carries the FICTIONAL banner, and has all 10 sections
html = build_dashboard.build(S)
check("dashboard FICTIONAL banner", "FICTIONAL DATA" in html, True)
for i, title in enumerate(["Overall sales performance", "Agriculture", "Food", "Cosmetics", "Total sales pipeline",
                           "Monthly and annual target achievement", "Important customer opportunities",
                           "Overdue actions", "Pending Founder approvals", "Recommended priorities"], start=1):
    check(f"dashboard section {i}", f"{i} · {title}" in html, True)

print()
print(f"{'ALL TESTS PASSED' if not failures else str(len(failures)) + ' FAILED: ' + ', '.join(failures)}")
sys.exit(1 if failures else 0)
