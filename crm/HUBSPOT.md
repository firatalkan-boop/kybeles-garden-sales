# HubSpot as the Sales CRM

Founder decision (Fırat, 14 Dec 2026): "You will use HubSpot as CRM."
Portal checked read-only on 14 Dec 2026 (VERIFIED, HubSpot connector): one deal pipeline "Accounts pipeline" (`default`)
with HubSpot's default stages; read and write access available for companies, contacts, deals, tasks, quotes, products,
line items. Home currency TRY (per `kybeles-garden-assistant/hubspot/reports/METHOD.md`).

## 1. What lives where
| Need from the directive | HubSpot object / field | Notes |
|---|---|---|
| Central customer database | Companies + contacts | Enriched daily by the assistant (agri + cosmetics companies) |
| Separate vertical views | Saved deal views / filters by Vertical | Vertical = property (proposed) or keyword split (§5) until then |
| Sales pipeline | Deals in "Accounts pipeline" | Stage map: `process/stage_map.csv` |
| Interaction history | Notes, emails, calls, meetings on deal/company | Assistant writes agri deal notes daily |
| Follow-up reminders, deadlines | Tasks (due date, owner) + deal "next action date" | |
| Sample tracking | Stage `sample_sent` + "Sample sent date" (proposed) | |
| Quotation tracking | Stage `proposal` + HubSpot quote or deal amount | Every quote founder-approved first |
| Order tracking | Closed Won deal per order; repeat orders = new deal, Deal type Existing | Invoices in `targets/actuals.csv` are the revenue truth |
| Lost opportunity records | Closed Lost + lost reason | |
| Segmentation | Company industry, Vertical, segment (proposed), country | |

## 2. What lives in this repo instead
Targets and actuals, the process, playbooks, market intelligence, approvals queue, reports, dashboard. No copy of the
customer database; snapshots pulled for KPI calculation are git-ignored.

## 3. Proposed HubSpot configuration (NOT applied — needs Fırat's approval, item SAL-HS-01 in `approvals/queue.csv`)
1. Stage labels per Option A (`process/stage_map.csv`, last column) — ids unchanged, history kept.
2. Deal properties: Vertical (Agriculture / Food / Cosmetics / Other) · Lead source (picklist) · Lost reason (picklist,
   `process/SALES_PROCESS.md` §5) · Deal type (New / Existing) · Sample sent date · Trial start date · Trial result
   (positive / neutral / negative / pending) · Next action (text) · Next action date · Product(s) (multi-select).
3. Saved views: one per vertical; "Overdue next action"; "Stale > 30 days"; "Proposal without amount".
4. One-off clean-up session per vertical: map the ~449 open deals to the new stages, close dead ones with a reason.
5. Overlap check with the assistant routines: they keep writing notes/tasks; Sales adds stage and field maintenance.

## 4. Access rules
| Phase | Sales may |
|---|---|
| Now (BUILT — NOT LIVE) | Read only. Pull snapshots for KPIs and tests. |
| After SAL-HS-01 approval | Apply exactly the approved configuration, once, and log it. |
| After live authorisation | Create/update deals, tasks and notes in agriculture and food; stage moves and field updates. **Never** delete or merge deals, change owners without instruction, or touch cosmetics records while the hold lasts. Every write logged in `reports/daily/`. |

## 5. Vertical classification until a Vertical property exists
Use the fixed keyword rules of `kybeles-garden-assistant/hubspot/reports/METHOD.md` §3 (cosmetics → agri → food → agri for
CHEMICALS → other), implemented in `tools/kpi.py` (`classify_vertical`). Report "Other/unclassified" separately; never
force it into a vertical.

## 6. Data quality baseline (VERIFIED, December CRM report, cut-off 5 Dec 2026)
1,865 deals · 449 open · 9 open deals with an amount · 267 open deals with no activity > 30 days · 332 open deals with past
close date · 1,300 lost deals without reason. Until these improve, pipeline value and conversion figures are indicative only,
and every report says so.
