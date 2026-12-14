#!/usr/bin/env python3
"""KPI engine for the Kybele's Garden AI Sales Department (standard library only).

Inputs
  snapshot JSON  (schema: tools/SNAPSHOT_SCHEMA.md; pulled from HubSpot read-only, or tests/fictional/)
  targets.csv    (targets/targets.csv; only status APPROVED rows are targets)
  actuals.csv    (targets/actuals.csv; invoices = revenue truth)
  queue.csv      (approvals/queue.csv)
  stage_map.csv  (process/stage_map.csv)

Usage
  python3 tools/kpi.py --snapshot S.json [--targets T.csv --actuals A.csv --queue Q.csv --stage-map M.csv] [--json out.json]
"""
import argparse
import calendar
import csv
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERTICALS = ["agriculture", "food", "cosmetics"]
FLOW_KPIS = {"revenue_usd", "new_customers", "new_qualified_opps", "quotations", "samples",
             "orders", "repeat_revenue_usd"}
STAGE_ORDER = ["lead_qualified", "discovery", "sample_sent", "trial", "proposal", "won", "lost"]
STALE_DAYS = 30
SAMPLE_FOLLOWUP_DAYS = {"agriculture": 14, "cosmetics": 21, "food": 21}

# ---------------------------------------------------------------- helpers

def d(s):
    """Parse 'YYYY-MM-DD' (or ISO timestamp) to date; None for empty."""
    if not s:
        return None
    return date.fromisoformat(str(s)[:10])


def num(x):
    try:
        return float(x) if x not in (None, "") else None
    except ValueError:
        return None


def read_csv(path):
    p = Path(path)
    if not p.exists():
        return []
    with p.open(newline="", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f)]


_FOLD = str.maketrans("İıIçğöşüÇĞÖŞÜ", "iiicgosucgosu")
COSM = r"kozmetik|komzetik|kosmetik|cosmetic|cosmo|beauty|guzellik|skin|cilt|parfum|perfume|fragrance|esans|sabun|soap|dermo|personal care|kisisel bakim|natural care|hair|krem|cream|serum|\bspa\b|glow"
AGRI = r"tarim|agro|agri|gubre|fidan|bahce|ciftci|ciftlik|farm|seed|tohum|fert|zirai|\bsera\b|meyve|fruit|mersini|blueberry|aronya|aronia|fistik|findik|bitki|plant|uretici|kooperatif|genetik|meralar|ziraat|hidroponik|grow|crop|bagcilik|cilek|zeytin|olive|algaeni"
FOOD = r"gida|food|drink|icecek|mutfak|sarap|makarna|fermente"


def classify_vertical(deal):
    """Vertical property if present, else the fixed keyword rules of the assistant's METHOD.md §3."""
    v = (deal.get("vertical") or "").strip().lower()
    if v in VERTICALS or v == "other":
        return v
    text = f"{deal.get('name', '')} {deal.get('company', '')}".translate(_FOLD).lower()
    ind = (deal.get("company_industry") or "").upper()
    if ind == "COSMETICS" or re.search(COSM, text):
        return "cosmetics"
    if ind == "FARMING" or re.search(AGRI, text):
        return "agriculture"
    if ind.startswith("FOOD") or ind in ("RESTAURANTS", "SUPERMARKETS") or re.search(FOOD, text):
        return "food"
    if ind == "CHEMICALS":
        return "agriculture"
    return "other"


def period_bounds(period):
    """'2027' | '2027-Q1' | '2027-01' -> (start, end) inclusive."""
    if re.fullmatch(r"\d{4}", period):
        y = int(period)
        return date(y, 1, 1), date(y, 12, 31)
    m = re.fullmatch(r"(\d{4})-Q([1-4])", period)
    if m:
        y, q = int(m.group(1)), int(m.group(2))
        sm = 3 * (q - 1) + 1
        em = sm + 2
        return date(y, sm, 1), date(y, em, calendar.monthrange(y, em)[1])
    m = re.fullmatch(r"(\d{4})-(\d{2})", period)
    if m:
        y, mo = int(m.group(1)), int(m.group(2))
        return date(y, mo, 1), date(y, mo, calendar.monthrange(y, mo)[1])
    raise ValueError(f"bad period: {period}")


def current_periods(as_of):
    q = (as_of.month - 1) // 3 + 1
    return {"month": f"{as_of.year}-{as_of.month:02d}", "quarter": f"{as_of.year}-Q{q}", "year": f"{as_of.year}"}


def in_period(dt, start, end):
    return dt is not None and start <= dt <= end


# ---------------------------------------------------------------- core

class Engine:
    def __init__(self, snapshot, targets, actuals, queue, stage_map):
        self.snap = snapshot
        self.as_of = d(snapshot["as_of"])
        self.data_label = snapshot.get("data_label", "UNKNOWN")
        self.currency = snapshot.get("currency", "TRY")
        self.stage = {r["hubspot_stage_id"]: (r["canonical_stage"], float(r["probability"])) for r in stage_map}
        self.deals = []
        for raw in snapshot.get("deals", []):
            deal = dict(raw)
            canon, prob = self.stage.get(deal.get("stage_id"), ("unknown", 0.0))
            deal["stage"] = canon
            deal["prob"] = prob
            deal["v"] = classify_vertical(deal)
            deal["amount_n"] = num(deal.get("amount"))
            deal["is_open"] = canon not in ("won", "lost")
            self.deals.append(deal)
        self.tasks = snapshot.get("tasks", [])
        self.targets = targets
        self.actuals = []
        for r in actuals:
            r = dict(r)
            r["date"] = d(r.get("invoice_date"))
            r["usd"] = num(r.get("amount_usd")) or 0.0
            r["vertical"] = (r.get("vertical") or "other").strip().lower()
            self.actuals.append(r)
        self.queue = queue
        self.periods = current_periods(self.as_of)
        # first invoice date per customer (for new / repeat)
        self.first_invoice = {}
        for r in sorted(self.actuals, key=lambda x: x["date"] or date.max):
            if r["date"] and r["customer"] not in self.first_invoice:
                self.first_invoice[r["customer"]] = r["date"]

    # -- selections
    def _deals(self, v):
        return [x for x in self.deals if v == "total" or x["v"] == v]

    def _inv(self, v, start, end):
        return [r for r in self.actuals if (v == "total" or r["vertical"] == v) and in_period(r["date"], start, end)]

    # -- KPIs for one vertical and one period (period-to-date, capped at as_of)
    def kpis(self, v, period):
        start, end = period_bounds(period)
        end = min(end, self.as_of)
        deals = self._deals(v)
        inv = self._inv(v, start, end)
        revenue = sum(r["usd"] for r in inv)
        new_cust = {r["customer"] for r in inv if in_period(self.first_invoice.get(r["customer"]), start, end)}
        repeat_rev = sum(r["usd"] for r in inv if self.first_invoice.get(r["customer"]) and self.first_invoice[r["customer"]] < start)
        won = [x for x in deals if x["stage"] == "won" and in_period(d(x.get("closedate")), start, end)]
        lost = [x for x in deals if x["stage"] == "lost" and in_period(d(x.get("closedate")), start, end)]
        open_ = [x for x in deals if x["is_open"]]
        closed = len(won) + len(lost)
        return {
            "revenue_usd": round(revenue, 2),
            "new_customers": len(new_cust),
            "new_qualified_opps": sum(1 for x in deals if in_period(d(x.get("createdate")), start, end)),
            "active_opps": len(open_),
            "quotations": sum(1 for x in deals if in_period(d(x.get("proposal_date")), start, end)),
            "samples": sum(1 for x in deals if in_period(d(x.get("sample_sent_date")), start, end)),
            "orders": len(won),
            "conversion_rate": round(len(won) / closed, 4) if closed else None,
            "aov_usd": round(revenue / len(inv), 2) if inv else None,
            "repeat_revenue_usd": round(repeat_rev, 2),
            "pipeline_value": round(sum(x["amount_n"] or 0 for x in open_), 2),
            "pipeline_weighted": round(sum((x["amount_n"] or 0) * x["prob"] for x in open_), 2),
            "open_without_amount": sum(1 for x in open_ if x["amount_n"] is None),
        }

    def funnel(self, v):
        """Open deals by stage + won/lost counts this year."""
        ys, ye = period_bounds(self.periods["year"])
        out = {s: 0 for s in STAGE_ORDER}
        for x in self._deals(v):
            if x["is_open"]:
                out[x["stage"]] = out.get(x["stage"], 0) + 1
            elif in_period(d(x.get("closedate")), ys, ye):
                out[x["stage"]] += 1
        return out

    # -- targets vs actual
    def target_rows(self):
        rows = []
        for t in self.targets:
            status = (t.get("status") or "").upper()
            if status not in ("APPROVED", "UNCONFIRMED", "PROPOSED"):
                continue
            start, end = period_bounds(t["period"])
            if self.as_of < start or self.as_of > end:
                continue  # only periods that contain the cut-off date
            actual = self.kpis(t["vertical"], t["period"]).get(t["kpi"])
            target = num(t["target"])
            total_days = (end - start).days + 1
            elapsed = (self.as_of - start).days + 1
            share = elapsed / total_days
            expected = target * share if t["kpi"] in FLOW_KPIS else target
            pct_full = (actual / target) if (actual is not None and target) else None
            pct_exp = (actual / expected) if (actual is not None and expected) else None
            if status != "APPROVED":
                verdict = "not approved"
            elif pct_exp is None:
                verdict = "no data"
            elif pct_exp >= 0.95:
                verdict = "on track"
            elif pct_exp >= 0.80:
                verdict = "at risk"
            else:
                verdict = "behind"
            rows.append({**t, "status": status, "actual": actual, "target_n": target,
                         "expected_to_date": round(expected, 2), "pct_of_target": pct_full,
                         "pct_of_expected": pct_exp, "verdict": verdict,
                         "gap_to_expected": round(expected - actual, 2) if actual is not None else None})
        return rows

    # -- actions
    def overdue(self):
        items = []
        for t in self.tasks:
            due = d(t.get("due_date"))
            if (t.get("status") or "").upper() != "COMPLETED" and due and due < self.as_of:
                deal = next((x for x in self.deals if str(x["id"]) == str(t.get("deal_id"))), None)
                items.append({"kind": "task overdue", "what": t.get("subject", ""), "deal": deal["name"] if deal else "",
                              "vertical": deal["v"] if deal else "", "since": due.isoformat(),
                              "days": (self.as_of - due).days})
        for x in self.deals:
            if not x["is_open"]:
                continue
            nad = d(x.get("next_action_date"))
            if nad and nad < self.as_of:
                items.append({"kind": "next action overdue", "what": x.get("next_action") or "(no text)", "deal": x["name"],
                              "vertical": x["v"], "since": nad.isoformat(), "days": (self.as_of - nad).days})
            if not nad:
                items.append({"kind": "no next action", "what": "set next action + date", "deal": x["name"],
                              "vertical": x["v"], "since": "", "days": 0})
            cd = d(x.get("closedate"))
            if cd and cd < self.as_of:
                items.append({"kind": "close date passed", "what": "update close date or close the deal", "deal": x["name"],
                              "vertical": x["v"], "since": cd.isoformat(), "days": (self.as_of - cd).days})
        return sorted(items, key=lambda i: -i["days"])

    def stale(self):
        out = []
        for x in self.deals:
            la = d(x.get("last_activity_date")) or d(x.get("createdate"))
            if x["is_open"] and la and (self.as_of - la).days > STALE_DAYS:
                out.append({"deal": x["name"], "vertical": x["v"], "stage": x["stage"], "days": (self.as_of - la).days})
        return sorted(out, key=lambda i: -i["days"])

    def top_opportunities(self, n=10):
        open_ = [x for x in self.deals if x["is_open"]]
        open_.sort(key=lambda x: (-(x["amount_n"] or 0) * x["prob"], -STAGE_ORDER.index(x["stage"]) if x["stage"] in STAGE_ORDER else 0))
        return [{"deal": x["name"], "company": x.get("company", ""), "vertical": x["v"], "stage": x["stage"],
                 "amount": x["amount_n"], "weighted": round((x["amount_n"] or 0) * x["prob"], 2),
                 "next_action": x.get("next_action") or "", "next_action_date": x.get("next_action_date") or "",
                 "owner": x.get("owner") or ""} for x in open_[:n]]

    def pending_approvals(self):
        out = []
        for r in self.queue:
            if (r.get("status") or "").upper() == "PENDING":
                age = (self.as_of - d(r["created"])).days if r.get("created") else None
                out.append({**r, "age_days": age})
        return sorted(out, key=lambda r: -(r["age_days"] or 0))

    def recommendations(self):
        """Rule-based starting points; the Sales Director edits them in the weekly report."""
        recs = []
        for row in self.target_rows():
            if row["verdict"] in ("behind", "at risk"):
                v = row["vertical"]
                head = f"{v}: {row['kpi']} {row['verdict']} ({row['pct_of_expected']:.0%} of expected to date). "
                if row["kpi"] in ("revenue_usd", "orders", "repeat_revenue_usd", "aov_usd"):
                    close_soon = [o for o in self.top_opportunities(50) if (v == "total" or o["vertical"] == v)
                                  and o["stage"] in ("proposal", "trial")][:3]
                    names = ", ".join(o["deal"] for o in close_soon) or "no deal at trial/proposal — build pipeline"
                    tail = f"Push: {names}."
                else:
                    still = max(0, (row["target_n"] or 0) - (row["actual"] or 0))
                    tail = f"{still:g} more needed by the end of {row['period']}; assign to the {v} manager."
                recs.append({"priority": 1, "vertical": v, "text": head + tail})
        for x in self.deals:
            ssd = d(x.get("sample_sent_date"))
            lim = SAMPLE_FOLLOWUP_DAYS.get(x["v"], 21)
            if x["is_open"] and x["stage"] == "sample_sent" and ssd and (self.as_of - ssd).days > lim:
                recs.append({"priority": 2, "vertical": x["v"],
                             "text": f"Follow up sample at {x['name']}: sent {(self.as_of - ssd).days} days ago, no trial started."})
            if x["is_open"] and x["stage"] == "proposal" and x["amount_n"] is None:
                recs.append({"priority": 2, "vertical": x["v"], "text": f"Add amount and close date to proposal {x['name']}."})
        st = self.stale()
        if st:
            recs.append({"priority": 3, "vertical": "total",
                         "text": f"{len(st)} open deal(s) without activity for >{STALE_DAYS} days: move forward, put on hold or close with reason."})
        od = [o for o in self.overdue() if o["kind"] == "task overdue"]
        if od:
            recs.append({"priority": 3, "vertical": "total", "text": f"{len(od)} overdue HubSpot task(s): close or reschedule."})
        old = [a for a in self.pending_approvals() if (a["age_days"] or 0) > 3]
        if old:
            recs.append({"priority": 1, "vertical": "total",
                         "text": f"{len(old)} approval(s) waiting >3 days for Fırat: " + ", ".join(a["id"] for a in old) + "."})
        return sorted(recs, key=lambda r: r["priority"])

    def summary(self):
        p = self.periods
        return {
            "as_of": self.as_of.isoformat(), "data_label": self.data_label, "currency": self.currency,
            "periods": p,
            "kpis": {v: {k: self.kpis(v, p[k]) for k in ("month", "quarter", "year")} for v in ["total"] + VERTICALS},
            "funnel": {v: self.funnel(v) for v in ["total"] + VERTICALS},
            "unclassified_open_deals": sum(1 for x in self.deals if x["is_open"] and x["v"] == "other"),
            "targets": self.target_rows(),
            "top_opportunities": self.top_opportunities(),
            "overdue": self.overdue(),
            "stale": self.stale(),
            "pending_approvals": self.pending_approvals(),
            "recommendations": self.recommendations(),
        }


def load(args):
    snap = json.loads(Path(args.snapshot).read_text(encoding="utf-8"))
    return Engine(snap, read_csv(args.targets), read_csv(args.actuals), read_csv(args.queue), read_csv(args.stage_map))


def add_common_args(ap):
    ap.add_argument("--snapshot", required=True)
    ap.add_argument("--targets", default=str(ROOT / "targets/targets.csv"))
    ap.add_argument("--actuals", default=str(ROOT / "targets/actuals.csv"))
    ap.add_argument("--queue", default=str(ROOT / "approvals/queue.csv"))
    ap.add_argument("--stage-map", default=str(ROOT / "process/stage_map.csv"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_common_args(ap)
    ap.add_argument("--json", help="write the summary JSON here")
    args = ap.parse_args()
    s = load(args).summary()
    out = json.dumps(s, indent=2, ensure_ascii=False, default=str)
    if args.json:
        Path(args.json).write_text(out, encoding="utf-8")
    else:
        sys.stdout.write(out + "\n")


if __name__ == "__main__":
    main()
