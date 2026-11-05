# Store s06 Opening and Closing Checklist Reference

Operational checklist rules and end-of-day register settlement verification for Store s06 across the 2026-08-01 to 2026-08-25 operational window (America/Los_Angeles timezone).

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Mandatory pre-opening protocol initiated at 05:30 shift start covering equipment dial-in, temperature logs, and drawer floats. |
| Z-Report | Final end-of-day POS reconciliation record generated at closing; Store s06 has 50 logged Z-reports (`pos_s06_z_reports`). |
| Sanitation Check | Food safety and area sanitization protocol logged in `sanitation_checks` (416 network rows, 2026-08-01 to 2026-08-26). |
| Register Session | Cashier drawer assignment linking POS transactions to drawer reconciliations in `register_reconciliations`. |

## Metric Formulas and Thresholds

- **Ticket Average** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`); baseline is $11.70 across 2,091 tickets totaling $24,455.19.
- **Item Attach Rate** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`); store target is 2.65 items/ticket (5,537 items / 2,091 tickets).
- **Settlement Variance** = `tender_amount` − `drawer_actual_cash` from `pos_s06_tenders` and `cash_drawer_counts`; threshold is exactly $0.00 without escalation.
- **Tender Realization** = SUM(`pos_s06_tenders.amount`) ÷ COUNT(`pos_s06_tenders.tender_id`); baseline is $12.89 across 2,021 tender transactions ($26,056.09 total).

## Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `CLOSED` | Shift ended, cash counted, and Z-report successfully finalized. | Yes |
| `OPEN` | Shift actively in progress; register session not yet audited. | No |
| `VARIANCE_REVIEW` | Settlement discrepancy identified in `int_cash_variances`; requires manager audit. | No |

## Reporting Caveats

- `pos_s06_tickets` gross sales ($24,455.19) differ from `pos_s06_tenders` gross amount ($26,056.09) due to tip line items and multi-tender splits.
- Task workflow tables `store_tasks` and `store_task_completions` contain 0 rows; task verification relies directly on `sanitation_checks` and `cash_drawer_counts`.
- Store s06 POS extract spans 2026-08-01 to 2026-08-25; August 26 closing operations remain unfinalized as of the 2026-08-26 15:30:00 simulation timestamp.
- Shift scheduling begins at 05:30 per `shift_templates`; any checklist action logged before 05:30 represents off-clock or early prep activity.