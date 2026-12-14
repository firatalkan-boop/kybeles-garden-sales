#!/usr/bin/env python3
"""Build the Founder dashboard (single self-contained HTML file, no dependencies).

Usage
  python3 tools/build_dashboard.py --snapshot S.json --out dashboard/index.html [same optional args as kpi.py]
"""
import argparse
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kpi  # noqa: E402

STAGE_LABEL = {"lead_qualified": "Lead – qualified", "discovery": "Discovery", "sample_sent": "Sample sent",
               "trial": "Trial / PoC", "proposal": "Proposal", "won": "Won (this year)", "lost": "Lost (this year)"}
V_LABEL = {"total": "All verticals", "agriculture": "Agriculture", "food": "Food", "cosmetics": "Cosmetics"}
V_NOTE = {
    "agriculture": "Next Algae™ + Algaenizer™",
    "food": "Market-development mode: product in R&D, no revenue target",
    "cosmetics": "Algaenium™ · supports Gamze Tunca · HubSpot cosmetics CRM on hold: data incomplete",
}
VERDICT = {  # status colour + icon + label (never colour alone)
    "on track": ("good", "✓", "On track"), "at risk": ("warning", "!", "At risk"),
    "behind": ("critical", "✕", "Behind"), "not approved": ("neutral", "–", "Not approved"),
    "no data": ("neutral", "?", "No data yet"),
}

CSS = """
:root{--plane:#f9f9f9;--surface:#ffffff;--ink:#191919;--ink2:#666666;--rule:#e4e4e4;--accent:#257de0;--track:#cce3fd;
--good:#0aac23;--warning:#fbb315;--critical:#dc3c3d;--neutral:#9a9a9a;--banner:#fff4f4}
@media (prefers-color-scheme: dark){:root{--plane:#0b0b0b;--surface:#191919;--ink:#efefef;--ink2:#9c9c9c;--rule:#333333;
--accent:#338ced;--track:#1f3550;--banner:#3a1d1d}}
*{box-sizing:border-box}body{margin:0;background:var(--plane);color:var(--ink);font:14px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
header{padding:20px 28px 8px}h1{margin:0;font-size:22px}h2{font-size:16px;margin:0 0 10px}h3{font-size:14px;margin:14px 0 6px;color:var(--ink2);font-weight:600}
.sub{color:var(--ink2)}main{padding:8px 28px 40px;display:grid;gap:16px}
.card{background:var(--surface);border:1px solid var(--rule);border-radius:10px;padding:16px 18px}
.banner{background:var(--banner);border:2px solid var(--critical);border-radius:10px;padding:10px 16px;font-weight:700}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.tile{border:1px solid var(--rule);border-radius:8px;padding:10px 12px}.tile .v{font-size:22px;font-weight:700}.tile .l{color:var(--ink2);font-size:12px}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:16px}
table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:5px 8px;border-bottom:1px solid var(--rule);vertical-align:top}
th{color:var(--ink2);font-weight:600;font-size:12px}td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
.bar{display:flex;align-items:center;gap:8px;margin:3px 0}.bar .lab{width:120px;color:var(--ink2);font-size:12px}
.bar .trk{flex:1;height:8px;background:var(--track);border-radius:4px;overflow:hidden}.bar .fill{height:100%;background:var(--accent);border-radius:4px}
.bar .num{width:40px;text-align:right;font-variant-numeric:tabular-nums}
.meter{height:10px;background:var(--track);border-radius:5px;overflow:hidden;min-width:120px}.meter>div{height:100%;border-radius:5px;background:var(--accent)}
.chip{display:inline-flex;white-space:nowrap;gap:4px;align-items:center;padding:1px 8px;border-radius:10px;font-size:12px;font-weight:600;border:1px solid}
.chip.good{color:var(--ink);border-color:var(--good)}.chip.good b{color:var(--good)}
.chip.warning{color:var(--ink);border-color:var(--warning)}.chip.warning b{color:var(--warning)}
.chip.critical{color:var(--ink);border-color:var(--critical)}.chip.critical b{color:var(--critical)}
.chip.neutral{color:var(--ink2);border-color:var(--neutral)}
ol.recs li{margin:4px 0}.muted{color:var(--ink2);font-size:12px}
"""


def e(x):
    return html.escape("" if x is None else str(x))


def money(x, cur=""):
    if x is None:
        return "–"
    return f"{cur}{x:,.0f}"


def pct(x):
    return "–" if x is None else f"{x:.0%}"


def tile(value, label):
    return f'<div class="tile"><div class="v">{e(value)}</div><div class="l">{e(label)}</div></div>'


def chip(verdict):
    cls, icon, label = VERDICT.get(verdict, ("neutral", "?", verdict))
    return f'<span class="chip {cls}"><b aria-hidden="true">{icon}</b>{e(label)}</span>'


def funnel_html(f):
    mx = max(f.values()) or 1
    rows = []
    for s in kpi.STAGE_ORDER:
        n = f.get(s, 0)
        w = 100 * n / mx
        rows.append(f'<div class="bar" title="{e(STAGE_LABEL[s])}: {n} deal(s)"><span class="lab">{e(STAGE_LABEL[s])}</span>'
                    f'<span class="trk"><span class="fill" style="display:block;width:{w:.1f}%"></span></span>'
                    f'<span class="num">{n}</span></div>')
    return "".join(rows)


def kpi_table(k, cur):
    lines = [("Revenue (invoiced, USD)", "revenue_usd", lambda x: money(x, "$")),
             ("Repeat-customer revenue (USD)", "repeat_revenue_usd", lambda x: money(x, "$")),
             ("New customers (first invoice)", "new_customers", str),
             ("New qualified opportunities", "new_qualified_opps", str),
             ("Samples sent", "samples", str), ("Quotations", "quotations", str),
             ("Orders (won deals)", "orders", str), ("Conversion (won ÷ closed)", "conversion_rate", pct),
             ("Average order value (USD)", "aov_usd", lambda x: money(x, "$"))]
    head = '<tr><th>KPI</th><th class="n">Month</th><th class="n">Quarter</th><th class="n">Year</th></tr>'
    body = "".join(f'<tr><td>{e(lbl)}</td>' + "".join(f'<td class="n">{e(fmt(k[p][key]) if k[p][key] is not None else "–")}</td>'
                                                       for p in ("month", "quarter", "year")) + "</tr>"
                   for lbl, key, fmt in lines)
    y = k["year"]
    body += (f'<tr><td>Active opportunities (now)</td><td class="n" colspan="3">{y["active_opps"]}</td></tr>'
             f'<tr><td>Pipeline value, raw / weighted ({e(cur)})</td><td class="n" colspan="3">'
             f'{money(y["pipeline_value"])} / {money(y["pipeline_weighted"])}</td></tr>'
             f'<tr><td>Open deals without amount</td><td class="n" colspan="3">{y["open_without_amount"]}</td></tr>')
    return f"<table>{head}{body}</table>"


def target_table(rows, vertical=None):
    rows = [r for r in rows if vertical is None or r["vertical"] == vertical]
    if not rows:
        return '<p class="muted">No targets for this view in the current period. Targets are set by Fırat (targets/targets.csv).</p>'
    out = ['<table><tr><th>Vertical</th><th>Period</th><th>KPI</th><th class="n">Actual</th><th class="n">Expected to date</th>'
           '<th class="n">Full target</th><th>Achievement</th><th>Status</th></tr>']
    for r in rows:
        p = r["pct_of_target"] or 0
        bar = (f'<div class="meter" title="{e(r["kpi"])}: {pct(r["pct_of_target"])} of full target, '
               f'{pct(r["pct_of_expected"])} of expected to date"><div style="width:{min(p, 1) * 100:.1f}%"></div></div>')
        out.append(f'<tr><td>{e(V_LABEL.get(r["vertical"], r["vertical"]))}</td><td>{e(r["period"])}</td><td>{e(r["kpi"])}</td>'
                   f'<td class="n">{money(r["actual"])}</td><td class="n">{money(r["expected_to_date"])}</td>'
                   f'<td class="n">{money(r["target_n"])} {e(r["unit"])}</td><td>{bar}</td><td>{chip(r["verdict"])}'
                   f'{"<div class=muted>" + e(r["note"]) + "</div>" if r["status"] != "APPROVED" else ""}</td></tr>')
    out.append("</table>")
    return "".join(out)


def target_compact(rows, vertical):
    """Narrow version for the vertical cards: KPI · period · actual / target · status."""
    rows = [r for r in rows if r["vertical"] == vertical]
    if not rows:
        return '<p class="muted">No targets for this view in the current period. Targets are set by Fırat (targets/targets.csv).</p>'
    out = ['<table><tr><th>KPI · period</th><th class="n">Actual / target</th><th>Status</th></tr>']
    for r in rows:
        out.append(f'<tr><td>{e(r["kpi"])} · {e(r["period"])}</td>'
                   f'<td class="n">{money(r["actual"])} / {money(r["target_n"])}</td><td>{chip(r["verdict"])}</td></tr>')
    out.append("</table>")
    return "".join(out)


def build(s):
    cur = s["currency"]
    k = s["kpis"]
    parts = [f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
             f"<title>Kybele's Garden – Sales dashboard {e(s['as_of'])}</title><style>{CSS}</style></head><body>"
             f"<header><h1>Kybele's Garden – Sales dashboard</h1><div class='sub'>Cut-off {e(s['as_of'])} · "
             f"month {e(s['periods']['month'])} · quarter {e(s['periods']['quarter'])} · year {e(s['periods']['year'])} · "
             f"data: {e(s['data_label'])}</div></header><main>"]
    if s["data_label"] != "LIVE":
        parts.append(f"<div class='banner'>⚠ {e(s['data_label'])} DATA — every company, deal and number on this page is "
                     f"invented for testing. Not Kybele's Garden's real performance.</div>")

    # 1. overall
    t = k["total"]
    parts.append("<section class='card'><h2>1 · Overall sales performance</h2><div class='tiles'>"
                 + tile(money(t["month"]["revenue_usd"], "$"), "Revenue this month (invoiced)")
                 + tile(money(t["year"]["revenue_usd"], "$"), "Revenue year to date")
                 + tile(t["year"]["orders"], "Orders year to date")
                 + tile(pct(t["year"]["conversion_rate"]), "Conversion YTD (won ÷ closed)")
                 + tile(t["year"]["active_opps"], "Active opportunities")
                 + tile(money(t["year"]["pipeline_weighted"]), f"Weighted pipeline ({cur})")
                 + "</div></section>")

    # 2-4 verticals
    parts.append("<div class='grid3'>")
    for i, v in enumerate(kpi.VERTICALS, start=2):
        kv = k[v]
        parts.append(f"<section class='card'><h2>{i} · {e(V_LABEL[v])}</h2><div class='muted'>{e(V_NOTE[v])}</div>"
                     f"<div class='tiles' style='margin-top:8px'>"
                     + tile(money(kv["year"]["revenue_usd"], "$"), "Revenue YTD")
                     + tile(kv["year"]["active_opps"], "Active opps")
                     + tile(money(kv["year"]["pipeline_weighted"]), f"Weighted pipeline ({cur})")
                     + "</div><h3>Pipeline by stage</h3>" + funnel_html(s["funnel"][v])
                     + "<h3>KPIs</h3>" + kpi_table(kv, cur)
                     + "<h3>Targets</h3>" + target_compact(s["targets"], v) + "</section>")
    parts.append("</div>")

    # 5 total pipeline
    rows = "".join(f"<tr><td>{e(STAGE_LABEL[st])}</td>" + "".join(f"<td class='n'>{s['funnel'][v].get(st, 0)}</td>" for v in kpi.VERTICALS)
                   + f"<td class='n'><b>{s['funnel']['total'].get(st, 0)}</b></td></tr>" for st in kpi.STAGE_ORDER)
    parts.append("<section class='card'><h2>5 · Total sales pipeline</h2><div class='grid3'><div>" + funnel_html(s["funnel"]["total"])
                 + f"<p class='muted'>Raw {money(t['year']['pipeline_value'])} {e(cur)} · weighted {money(t['year']['pipeline_weighted'])} {e(cur)} · "
                 f"{t['year']['open_without_amount']} open deal(s) without amount · {s['unclassified_open_deals']} open deal(s) not classified to a vertical.</p></div>"
                 "<div><table><tr><th>Stage</th><th class='n'>Agri</th><th class='n'>Food</th><th class='n'>Cosm.</th><th class='n'>Total</th></tr>"
                 + rows + "</table></div></div></section>")

    # 6 targets
    parts.append("<section class='card'><h2>6 · Monthly and annual target achievement</h2>" + target_table(s["targets"])
                 + "<p class='muted'>Flow KPIs are compared with the pro-rata target to date; status ✓ ≥ 95 %, ! 80–95 %, ✕ &lt; 80 %. "
                 "Only APPROVED targets get a status.</p></section>")

    # 7 opportunities
    orow = "".join(f"<tr><td>{e(o['deal'])}</td><td>{e(V_LABEL.get(o['vertical'], o['vertical']))}</td><td>{e(STAGE_LABEL.get(o['stage'], o['stage']))}</td>"
                   f"<td class='n'>{money(o['amount'])}</td><td class='n'>{money(o['weighted'])}</td><td>{e(o['next_action'])}</td>"
                   f"<td>{e(o['next_action_date'])}</td><td>{e(o['owner'])}</td></tr>" for o in s["top_opportunities"])
    parts.append(f"<section class='card'><h2>7 · Important customer opportunities</h2><table><tr><th>Deal</th><th>Vertical</th><th>Stage</th>"
                 f"<th class='n'>Amount ({e(cur)})</th><th class='n'>Weighted</th><th>Next action</th><th>Due</th><th>Owner</th></tr>{orow}</table></section>")

    # 8 overdue
    od = s["overdue"]
    odrow = "".join(f"<tr><td>{e(o['kind'])}</td><td>{e(o['deal'])}</td><td>{e(V_LABEL.get(o['vertical'], o['vertical']))}</td>"
                    f"<td>{e(o['what'])}</td><td class='n'>{o['days'] or ''}</td></tr>" for o in od[:15])
    parts.append(f"<section class='card'><h2>8 · Overdue actions ({len(od)})</h2><table><tr><th>Type</th><th>Deal</th><th>Vertical</th>"
                 f"<th>What</th><th class='n'>Days late</th></tr>{odrow}</table>"
                 + (f"<p class='muted'>Showing 15 of {len(od)}. Stale deals (no activity &gt; 30 days): {len(s['stale'])}.</p>" if len(od) > 15
                    else f"<p class='muted'>Stale deals (no activity &gt; 30 days): {len(s['stale'])}.</p>") + "</section>")

    # 9 approvals
    ap = s["pending_approvals"]
    aprow = "".join(f"<tr><td>{e(a['id'])}</td><td>{e(a['summary'])}</td><td>{e(a['vertical'])}</td><td class='n'>{e(a['age_days'])}</td></tr>" for a in ap)
    parts.append(f"<section class='card'><h2>9 · Pending Founder approvals ({len(ap)})</h2><table><tr><th>ID</th><th>What</th><th>Vertical</th>"
                 f"<th class='n'>Days waiting</th></tr>{aprow}</table><p class='muted'>Approve with “APPROVE &lt;ID&gt;” (approvals/APPROVALS.md).</p></section>")

    # 10 priorities
    recs = "".join(f"<li><b>P{r['priority']}</b> · {e(r['text'])}</li>" for r in s["recommendations"]) or "<li>No rule-based priorities today.</li>"
    parts.append(f"<section class='card'><h2>10 · Recommended priorities</h2><ol class='recs'>{recs}</ol>"
                 "<p class='muted'>Rule-based starting list; the Sales Director's weekly report gives the final priorities.</p></section>")

    parts.append("</main></body></html>")
    return "".join(parts)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    kpi.add_common_args(ap)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    s = kpi.load(args).summary()
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(build(s), encoding="utf-8")
    print(f"dashboard written: {args.out} ({s['data_label']}, cut-off {s['as_of']})")


if __name__ == "__main__":
    main()
