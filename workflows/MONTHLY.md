---
name: sales-monthly
when: 2nd of each month 10:00 TR (proposed; runs after the assistant's hubspot-crm-monthly, same cut-off)
roles: Sales Director (with manager inputs)
---

# Monthly management report

Cut-off = last day of the previous month (`as_of` in the snapshot). Reuse the numbers of the assistant's monthly CRM report
(`kybeles-garden-assistant/hubspot/reports/YYYY-MM_CRM_performance_report.md`, METHOD.md) where they overlap; do not
recompute them differently. If they disagree with `tools/kpi.py`, explain the difference (definitions, cut-off).

1. Ask Fırat (via the weekly report the week before) for the month's invoice export; load it into `targets/actuals.csv`.
   No export → revenue section says "UNKNOWN — invoices not received" and uses HubSpot won amounts only, labelled as such.
2. Snapshot as of the cut-off + KPIs + dashboard.
3. Fill `reports/templates/monthly.md` → `reports/monthly/YYYY-MM_management_report.md`:
   target vs actual (month, quarter, year) · performance by vertical · pipeline development (month-on-month) · customer
   acquisition · revenue development · conversion rates · major opportunities · underperforming areas with causes ·
   next month's action plan · continuous-improvement findings (segments, products, markets, lead sources, lost reasons,
   reorder gaps) and the playbook changes made.
4. Deliver as in the weekly run. Commit and push.
