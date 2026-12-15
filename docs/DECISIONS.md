# Founder decisions log (append-only)

| Date | Decision | Source (verbatim where possible) | Effect |
|---|---|---|---|
| 2026-12-14 | Build the AI Sales Department per the Master Architecture & Implementation Directive, in phases; read-only review and plan first; no live operations until explicitly authorised | Fırat, directive in chat, 14 Dec 2026 | Status BUILT — NOT LIVE |
| 2026-12-14 | HubSpot is the CRM | Fırat, 14 Dec 2026: "You will use HubSpot as CRM." | No file-based customer database; `crm/HUBSPOT.md` |
| 2026-12-14 | The AI Sales Department owns all sales tasks from now on | Fırat, 14 Dec 2026: "You will do all from now on. All the sales tasks are your responsibility." | Sales items taken over from the assistant's open-tasks into `tasks/SALES_TASKS.md`; weekday 08:45 TR daily run scheduled (scheduled task trig_014PXvyif7odfwkk3Jo24DVS, fires into the AI Sales Department session). HubSpot stays read-only, and each external send still needs Fırat's OK on the exact text, until he says otherwise |
| 2026-12-15 | Sales writes its own HubSpot notes/tasks (not Yapay Bey); work moves to a local session | Fırat, 15 Dec 2026: "No. You will do all of them. So, we will work local from now on." | CLAUDE.md rule 2 updated; local set-up DONE 15 Dec: repo cloned to Belgeler\ai-sales-department; the local desktop session "AI Sales Department" owns all sales operations (Fırat, 15 Dec: "All sales operation are this session's task. Get the info from cloud session.") |
| 2026-12-15 | Daily sales run moves to this laptop | Fırat, 15 Dec 2026: "Yes, move it" | Cloud trigger trig_014PXvyif7odfwkk3Jo24DVS DISABLED (its 15 Dec run had failed: access denied). Local scheduled task `sales-daily-run`, weekdays 08:45 TR (+ up to ~15 min jitter), runs in this folder and reports into the "AI Sales Department" session. Needs the app open and the laptop awake |
| 2026-12-14 | Private repo `firatalkan-boop/kybeles-garden-sales` created and Claude GitHub App given access | Fırat, 14 Dec 2026: "I created the repo, push it now" / "I gave the Claude app access, push it now" | Source of truth = this repo; `git pull` before work, push after |

## Defaults applied until Fırat decides (recorded so they can be reversed)
| Topic | Default used | Where | Decision needed |
|---|---|---|---|
| Cosmetics | AI Cosmetics Manager **supports** Gamze; HubSpot cosmetics CRM hold respected | `org/cosmetics-manager.md` | Confirm, or lift the hold / change the role |
| Food | Market-development mode, no revenue target | `org/food-manager.md` | Confirm, and give the expected product release date |
| HubSpot stages | Canonical stages aligned with Option A of the December CRM report; HubSpot unchanged | `process/stage_map.csv`, SAL-HS-01 | Approve Option A / B or keep current stages |
| Targets | No approved targets; 2026 plan carried as UNCONFIRMED | `targets/targets.csv`, SAL-TGT-001 | Approve the method + FX convention; supply invoice export |
