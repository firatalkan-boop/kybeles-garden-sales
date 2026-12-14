# Founder review — Kybele's Garden AI Sales Department (Phase 4)

Prepared 14 Dec 2026 by the Sales Director role. Status: **BUILT — NOT LIVE.** Nothing has been sent, no customer contacted,
nothing written to HubSpot.

## 1. Architecture in one page
- **Four roles, one repo:** Sales Director + Agriculture / Food / Cosmetics Managers (`org/`). They are instruction files that
  one scheduled Claude run plays in turn, not four separate agents.
- **HubSpot is the CRM** (your decision). The repo holds what HubSpot cannot: process, targets, approvals, playbooks,
  research, reports, dashboard.
- **Rhythm:** daily (weekdays), weekly (Monday) and monthly (2nd) runs (`workflows/`), delivered through your existing
  Briefs / Yapay Bey channel. Nothing scheduled yet.
- **Control:** every external action, price, order, contract, spend, target and HubSpot change waits in
  `approvals/queue.csv` for `APPROVE SAL-…` from you.
- **Reuse instead of duplication:** assistant routines (deal notes, enrichment, monthly CRM report), Algaenizer country
  database, firma-bulma-agenti cosmetics leads, daily cosmetics news brief.

## 2. How each role operates (example: one week)
| Day | Agriculture Manager | Cosmetics Manager | Food Manager | Sales Director |
|---|---|---|---|---|
| Mon | Weekly vertical report | Weekly report + Gamze's account briefs | Launch checklist status | Consolidated founder report, priorities, corrective actions |
| Tue–Fri | Overdue follow-ups, samples, trial check-ins, 3 new prospects max/day, top 3 actions | Follow-up list for Gamze, news signals | Inbound enquiries, target mapping | Flags anything needing you today |
| 2nd of month | — | — | — | Monthly management report + continuous-improvement review |

Example of a finished weekly founder report (fictional): `tests/fictional/weekly_founder_FICTIONAL.md`.

## 3. Target tracking (demonstrated with fictional data)
`tools/kpi.py` computes the KPIs you listed, separately for each vertical and in total, for month, quarter and year:
revenue, new customers, new qualified opportunities, active opportunities, quotations, samples, orders, conversion rate,
average order value, repeat-customer revenue and pipeline value (raw and weighted). It compares them with **approved**
targets only, pro-rata to date, and marks each ✓ on track / ! at risk / ✕ behind. A behind KPI produces a recommended action
(push named deals for revenue; "N more needed" for activity KPIs).
Fictional run (cut-off 15 Mar 2027): agriculture Q1 revenue ✓ on track; agriculture 2027 ✕ behind (49 % of expected);
total ! at risk (86 %); a PROPOSED target is shown but never judged. 62 automated checks pass (`python3 tests/run_tests.py`).
Dashboard: `dashboard/dashboard_FICTIONAL.html` (all 10 sections you asked for; light and dark mode).

## 4. Sample customer journey
`tests/fictional/journey.md`: one fictional producer from research to reorder, with each step's owner, record and the five
points where your approval is required (outreach, quotation, discount, accepting the order, reorder offer).

## 5. Missing company information
| # | Missing | Why it matters | Who |
|---|---|---|---|
| 1 | Approved 2027 targets per vertical (and confirm/replace the 2026 plan) | Without them every status reads "no approved target" | Fırat |
| 2 | Invoice export Jun 2024 – Dec 2026 (customer, date, amount, currency, product) and monthly thereafter | Revenue truth, new/repeat customers, AOV, target proposal | Fırat / accounting |
| 3 | FX convention for USD targets vs TRY invoices/HubSpot | Comparable numbers | Fırat / accounting |
| 4 | Price list / pricing logic and discount limits per product | Quotation drafts; pricing recommendations | Fırat |
| 5 | Cosmetics: TDS/INCI/safety documents approved for sending; MOQ and sample terms | Cosmetics offers | Fırat / Gamze / R&D |
| 6 | Food: product list and expected release date | When Food switches from market development to selling | Fırat / R&D |
| 7 | Export priorities and registration status per country (agri microbial products) | Which markets the Agriculture Manager may target | Fırat |
| 8 | Who in the team executes approved actions (sends emails, ships samples) per vertical | Execution after approval | Fırat |
| 9 | Escalation threshold per vertical (TRY) | Which deals the Director reports individually | Fırat |
| 10 | Capacity limits for 2027 (agri t/year, cosmetics kg/year) | Target sanity check | Fırat |

## 6. Decisions requiring your input (short list)
1. **SAL-HS-01** — HubSpot configuration: Option A stage labels (or B, or keep), 10 deal properties, vertical views,
   one-off clean-up of the ~449 open deals.
2. **SAL-TGT-001** — target method and FX convention; then the Director drafts 2027 targets for approval.
3. **Cosmetics** — keep the AI role as support for Gamze with the HubSpot hold, or lift the hold.
4. **Food** — confirm market-development mode until product release.
5. **Repository** — allow the private GitHub repo `firatalkan-boop/kybeles-garden-sales` so the work persists and routines can run.
6. **SAL-LIVE-01** — when ready: authorise live operations (schedule daily/weekly/monthly runs; HubSpot writes for agri and food).
