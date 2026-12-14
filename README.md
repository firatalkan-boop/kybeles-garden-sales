# Kybele's Garden — AI Sales Department

A lean, target-driven B2B sales team for Agriculture (Next Algae™, Algaenizer™), Food and Cosmetics (Algaenium™).
**Status: BUILT — NOT LIVE.** HubSpot is the CRM. Start with `docs/FOUNDER_REVIEW.md`.

| Read | For |
|---|---|
| `CLAUDE.md` | Rules every role follows |
| `org/` | Four roles and reporting lines |
| `process/SALES_PROCESS.md` | 13-step process, stages, exit criteria |
| `crm/HUBSPOT.md` | How HubSpot is used; proposed configuration |
| `targets/TARGET_FRAMEWORK.md` | KPIs and how targets are approved |
| `approvals/APPROVALS.md` | What needs Fırat's approval and how to give it |
| `workflows/` | Daily, weekly, monthly runs |
| `docs/FOUNDER_REVIEW.md` | Architecture, demo, missing information, decisions |

## Commands (Python 3 standard library only)
```bash
python3 tests/run_tests.py
```
```bash
python3 tools/build_dashboard.py --snapshot tests/fictional/snapshot_FICTIONAL.json --targets tests/fictional/targets_FICTIONAL.csv --actuals tests/fictional/actuals_FICTIONAL.csv --queue tests/fictional/queue_FICTIONAL.csv --out dashboard/dashboard_FICTIONAL.html
```
Live (after authorisation): pull a snapshot per `tools/HUBSPOT_PULL.md`, then
```bash
python3 tools/build_dashboard.py --snapshot data/snapshots/YYYY-MM-DD.json --out dashboard/index.html
```
