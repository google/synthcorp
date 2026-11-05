# Store s03 Shift Handover Reference

Operating window evaluated at simulation timestamp 2026-08-04 15:30:00 under the America/Los_Angeles timezone.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal operating cycle tracked in `register_sessions` (72 network sessions across 18 registers). |
| Cash Drawer Count | Currency verification audit logged in `cash_drawer_counts` (72 records network-wide). |
| Register Reconciliation | Balancing event matching physical currency to POS totals in `register_reconciliations` (72 records). |
| Z-Report | Final end-of-day register closure record stored in `pos_s03_z_reports` (6 historical reports). |

## Operational Metric Formulas

- **Average Ticket Amount** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 baseline is $9.88 across 252 tickets ($2,488.69 total revenue).
- **Average Item Price** = SUM(`pos_s03_ticket_items.amount`) ÷ COUNT(`pos_s03_ticket_items.item_id`). Store s03 baseline is $4.30 across 595 line items ($2,556.25 total).
- **Average Tender Amount** = SUM(`pos_s03_tenders.amount`) ÷ COUNT(`pos_s03_tenders.tender_id`). Store s03 baseline is $10.91 across 243 settled tenders ($2,651.67 total).
- **Shift Coverage Ratio** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`). System benchmark is 1.0 (240 punches for 240 assignments across 9 shift templates).

## Store Activity Baseline

| Entity Table | Store s03 Records | Store s03 Gross Amount | Window Earliest | Window Latest |
| --- | --- | --- | --- | --- |
| `pos_s03_tickets` | 252 | $2,488.69 | 2026-08-01 | 2026-08-03 |
| `pos_s03_ticket_items` | 595 | $2,556.25 | 2026-08-01 | 2026-08-03 |
| `pos_s03_tenders` | 243 | $2,651.67 | 2026-08-01 | 2026-08-03 |
| `pos_s03_z_reports` | 6 | — | 2026-08-01 | 2026-08-03 |

## Reporting Caveats

- `pos_s03_tickets`, `pos_s03_ticket_items`, `pos_s03_tenders`, and `pos_s03_z_reports` cover closed trade through 2026-08-03; intraday receipts for 2026-08-04 up to 15:30:00 remain unbatched.
- Network data integrity shows 2 records in `pos_sync_errors` that must be cleared before cross-store reconciliation.
- Scheduled shifts originate from `shift_templates` spanning 05:30 to 13:00; midday turnovers occurring at 15:30:00 require second-shift staffing assignment verification.
- Time punches (`time_punches`) and break logs (`break_records`) must balance 1:1 against `shift_assignments` (240 rows each).