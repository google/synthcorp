# Customer Complaint Resolution & Service Recovery Reference

Operational snapshot as of 2026-08-16 11:00:00 across 26 company stores.

## 1. Terminology

| Term | Definition |
| --- | --- |
| CS Ticket | Record in `cs_tickets` (355 rows) logging store-level customer issues. |
| Escalation | Record in `cs_escalations` (355 rows) tracking tier-2 recovery actions. |
| Refund Request | Entry in `refund_requests` (230 rows, $2,763.00 gross) submitted for ticket remediation. |
| Goodwill Credit | Store-level recovery voucher in `goodwill_credits` (230 rows, $2,332.50 gross). |
| POS Refund | Terminal cash/card reversal logged in `refunds` (32 rows, $168.00 gross). |

## 2. Bespoke Metric Formulas & Thresholds

- **Standard Ticket Refund Amount** = $8.00 flat credit applied per qualifying item complaint; evaluated via `refund_requests.amount`.
- **Goodwill Recovery Value** = SUM(`goodwill_credits.amount`) ÷ COUNT(`goodwill_credits.id`), averaging $10.14 across 230 issuances.
- **POS Refund Rate** = COUNT(`refunds.id`) [32] ÷ COUNT(`receipts.id`) [12,171] = 0.26% of store receipts.
- **Escalation Coverage** = COUNT(`cs_escalations.id`) ÷ COUNT(`cs_tickets.id`) = 100% (355 of 355 tickets logged an escalation).

## 3. Status Encodings & Root Cause Categories

`complaint_categories` contains 8 operational categories assigned across `cs_tickets`.

| Stored Value / Code | Operational Meaning | Counts as Valid Complaint |
| --- | --- | --- |
| `CAT_FOOD_SAFETY` | Product quality, foreign object, or temperature defect | Yes |
| `CAT_SERVICE_SPEED` | Excessive order wait time at register or drive-thru | Yes |
| `CAT_ORDER_ACCURACY` | Missing modifier or incorrect recipe assembly | Yes |
| `CAT_STAFF_BEHAVIOR` | Store associate interaction or service grievance | Yes |
| `ZREL` | Standard operational recovery completed; resolved | Yes |

## 4. Reporting Caveats

- `refund_requests` (230 rows) reflect Zendesk/CS intake; POS register reversals (`refunds`, 32 rows, average $5.25) are logged separately in store POS data.
- 0 rows exist in `cs_satisfaction_ratings` and `cs_ticket_messages`; evaluate agent performance strictly via `cs_escalations` and `int_ticket_sla` (191 rows).
- Incident reports (`incident_reports`, 33 rows) are reserved for safety/regulatory events and do not join to standard $8 complaint refunds.