# Target-setting framework (founder-owned targets)

**No approved targets exist yet.** The only targets on file are the founders' 2026 plan as stated in February 2026
(total USD 500K: agriculture USD 400K, cosmetics USD 100K; source: marketing `company/goals.md` v3 draft, "S6").
They are carried in `targets.csv` with status `UNCONFIRMED` and end on 31 Dec 2026. 2027 targets are on Fırat's open list
("2027 company targets (December)").

## 1. How a target becomes real
1. Sales Director drafts rows with `status = PROPOSED` using §3, with the basis in `note`.
2. Fırat approves in chat: `APPROVE SAL-TGT-<id>` (or edits the numbers: `APPROVE SAL-TGT-<id> WITH CHANGES: …`).
3. The Director records the verbatim message in `approvals/queue.csv` and changes the rows to `APPROVED`
   (`set_by = Fırat`, `set_date`). Only `APPROVED` rows are used as targets in reports and the dashboard.
4. A change later = a new approval; the old row is kept with status `SUPERSEDED`.

## 2. KPIs tracked separately per vertical (agriculture, food, cosmetics) and for the total
| KPI id | Definition | Source | Type |
|---|---|---|---|
| `revenue_usd` | Invoiced revenue in the period (month / quarter / year) | `actuals.csv` | flow |
| `new_customers` | Customers whose first-ever invoice falls in the period | `actuals.csv` | flow |
| `new_qualified_opps` | Deals created (qualified) in the period | HubSpot | flow |
| `active_opps` | Open deals at the cut-off date | HubSpot | stock |
| `quotations` | Deals that reached `proposal` in the period | HubSpot | flow |
| `samples` | Deals with a sample sent date in the period | HubSpot | flow |
| `orders` | Deals closed won in the period | HubSpot | flow |
| `conversion_rate` | Won ÷ (won + lost), by close date in the period | HubSpot | ratio |
| `aov_usd` | Invoiced revenue ÷ number of invoices in the period | `actuals.csv` | ratio |
| `repeat_revenue_usd` | Invoiced revenue from existing customers (had an invoice before the period) | `actuals.csv` | flow |
| `pipeline_value` | Sum of open deal amounts, raw and weighted by stage probability (HubSpot home currency) | HubSpot | stock |

Flow KPIs are compared with a **pro-rata** target (target × share of the period elapsed). Stock and ratio KPIs are compared
with the full target. Status: ✓ on track ≥ 95 % · ! at risk 80–95 % · ✕ behind < 80 % · "no approved target".

## 3. Proposed method for 2027 targets (for Fırat to approve or replace)
Build each vertical's annual revenue target from the bottom up, then sanity-check it top-down:
1. **Base:** last 12 months of invoices per vertical (existing customers and their reorder pattern).
2. **Retention:** expected repeat revenue = existing customers × observed reorder rate × their average order.
3. **New business:** open pipeline by stage × stage probability (`process/stage_map.csv`), plus new deals needed =
   (target − repeat − weighted pipeline) ÷ (win rate × average order value).
4. **Activity targets derived from revenue:** quotations, samples and qualified opportunities needed per month, using
   observed stage conversion (December CRM report baseline; replace with fresh data monthly).
5. **Seasonality:** agriculture phased by the planting/application calendar; cosmetics by PoC/decision lead times (3–6 months).
6. **Top-down check:** compare with the funding plan and capacity (agri up to 500 t/year; cosmetics ~1 t/year in 2026).
7. **Food:** no revenue target until a sellable product exists; market-development KPIs only.

What the Director needs to produce the draft: the invoice export for Jun 2024 – Dec 2026 (customer, date, amount,
currency, product/vertical), the FX convention (§4), and Fırat's growth ambition / funding-plan figures for 2027.

## 4. Currency (decision needed)
Targets are proposed in USD (as the 2026 plan was). HubSpot amounts are in TRY. Proposed convention: invoices converted at
the invoice-date rate used by accounting (`fx_source` column); pipeline shown in TRY and not mixed with USD totals.

## 5. Escalation threshold (optional row)
`kpi = escalation_threshold` per vertical: deals at or above this value (TRY) are reported to the Director individually.
