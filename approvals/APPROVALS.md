# Founder approval protocol

Fırat holds final commercial authority. The AI sales team proposes; Fırat decides.

## 1. Always needs Fırat's approval, item by item
- Sending any external commercial communication (email, message, LinkedIn, call script used by an AI, proposal).
- Any quotation, price, discount, special payment term or pilot price.
- Promising or shipping samples beyond the standing sample rule (agri: ≤ 5 L per product, max 3 products, once per company, team-approved).
- Accepting an order on behalf of the company.
- Signing or accepting any contract, NDA, distribution or exclusivity term.
- Committing company resources, budgets, travel, fairs, payments or any spend.
- Changing HubSpot configuration or starting HubSpot writes (SAL-HS-…).
- Setting or changing targets (SAL-TGT-…).
- Activating live sales operations (SAL-LIVE-…).

## 2. Allowed without approval (inside this repo / read-only)
Market research, prospect identification, qualification notes, strategies, drafts, internal follow-up lists,
pricing *recommendations*, read-only HubSpot pulls, reports and the dashboard.

## 3. How to approve
Each item has an id in `queue.csv` (`SAL-<type>-<nnn>`). Valid approval = a message from Fırat containing the id and a verb:
`APPROVE SAL-…`, `REJECT SAL-…`, or `APPROVE SAL-… WITH CHANGES: …`.
"ok", "looks good", silence, a deadline passing or an earlier approval of something similar are **not** approvals.
The Director records Fırat's message verbatim, with date, in `queue.csv` (`founder_message`, `decided_date`).
An approval covers exactly the item and its artifact as queued; if the text changes, it needs a new approval.

## 4. Who executes
Until live authorisation, approved external actions are executed by a human (Fırat or the named team member), who tells
the team; the Director then marks the row `EXECUTED` with the date.
