# Customer Complaint Resolution Report Reference

Operational snapshot as of 2026-08-24 11:00:00 across 26 stores, covering 552 logged tickets, 552 escalations, and 6 customer support agents.

## 1. Terminology

| Term | Definition |
| --- | --- |
| CS Ticket | Record in `cs_tickets` (552 rows); primary incident entity. |
| Escalation | Entry in `cs_escalations` (552 rows); triggers supervisor review. |
| Refund Request | Customer claim in `refund_requests` (358 rows, $4,317.50 total, $12.06 avg). |
| Goodwill Credit | Discretionary compensation in `goodwill_credits` (358 rows, $3,617.50 total, $10.10 avg). |
| POS Refund | Completed register return in `refunds` (48 rows, $352.00 total, $7.33 avg). |

## 2. Bespoke Metric Formulas

- **Goodwill Compensation Ratio** = SUM(`goodwill_credits.amount`) ÷ SUM(`refund_requests.amount`). Evaluates to $3,617.50 ÷ $4,317.50 (83.79%).
- **Ticket Escalation Rate** = COUNT(`cs_escalations.ticket_id`) ÷ COUNT(`cs_tickets.ticket_id`). Reads `cs_escalations` and `cs_tickets`; fixed at 1.0 (100.0%).
- **Executed Refund Variance** = SUM(`refund_requests.amount`) − SUM(`refunds.amount`). Reads `refund_requests.amount` ($4,317.50) and `refunds.amount` ($352.00); tracks unexecuted POS disbursements ($3,965.50).

## 3. Status and Category Encodings

| Stored Value | Category / Entity Meaning | Triggers Recovery Action |
| --- | --- | --- |
| `complaint_categories` | 8 distinct root-cause complaint classifications. | Yes |
| `refund_requests` | 358 customer refund claims requesting restitution. | Yes |
| `goodwill_credits` | 358 appeasement credits issued to customer profiles. | Yes |
| `refunds` | 48 store POS-settled tender reversals. | No |

## 4. Reporting Caveats

- `cs_ticket_messages`, `cs_ticket_tags`, and `cs_satisfaction_ratings` contain 0 rows; detailed correspondence is stored strictly in `zd_ticket_comments` (651 rows).
- Operational warehouse model `fct_cs_tickets` contains 357 rows spanning 2026-08-08 to 2026-08-23; tickets logged on 2026-08-24 remain in `cs_tickets` and `zd_tickets` (651 rows).
- In-store register `refunds` (48 records, $352.00) reflect direct POS payouts and do not match 1:1 with central `refund_requests` (358 records, $4,317.50).
- Support coverage is distributed across exactly 6 active customer support agents in `cs_agents`.