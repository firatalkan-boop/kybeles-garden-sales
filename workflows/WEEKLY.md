---
name: sales-weekly
when: Mondays 09:00 TR (proposed; not scheduled until SAL-LIVE-01 is approved)
roles: three managers, then Sales Director
---

# Weekly sales run

1. Fresh snapshot (full pull, all deals) + KPIs + dashboard:
   `python3 tools/build_dashboard.py --snapshot data/snapshots/YYYY-MM-DD.json --out dashboard/index.html`
2. **Each manager** fills `reports/templates/weekly_manager.md` → `reports/weekly/YYYY-Www_<vertical>.md`:
   new customers identified · new qualified opportunities · meetings and interactions · samples and quotations ·
   orders and revenue · lost opportunities with reasons · problems and required decisions · priorities for next week.
   Facts from HubSpot / invoices only; every number has its source.
3. **Sales Director** consolidates `reports/templates/weekly_founder.md` → `reports/weekly/YYYY-Www_founder.md`:
   - target vs actual per vertical (approved targets only), with ✓ / ! / ✕;
   - gap analysis for every ! and ✕ (cause checklist in `org/sales-director.md`);
   - corrective-action table: last week's actions (done? effect?) and this week's (owner, deal, reminder date if Fırat set one, expected effect);
   - top 3 priorities per vertical; pending approvals oldest first; decisions needed from Fırat.
4. **Deliver** to Fırat: one-pager PNG + Briefs Google Doc + Yapay Bey queue block (assistant `routines/CLOUD_RULES.md` §2–3;
   one-pager style = `kybeles-garden-assistant/tools/onepager_template.html`, unchanged).
5. Commit and push.
