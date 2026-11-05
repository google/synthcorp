# Store s08 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation tracking for Store s08 as of 2026-08-20 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Opening Task | Morning operational readiness tasks initiated under `shift_templates` (earliest start `05:30`). |
| Z-Report | Final end-of-day register settlement verification recorded in `pos_s08_z_reports`. |
| Sanitation Check | Food safety and cleaning verification logged in `sanitation_checks`. |
| Drawer Reconciliation | Physical cash count comparison against POS ledger in `cash_drawer_counts` and `register_reconciliations`. |

## Metric Formulas and Thresholds

- **Settlement Variance** = `actual_amount` − `expected_amount` read from `register_reconciliations`; tolerance threshold is strictly $0.00.
- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; Store s08 baseline is $10.64 ($18,288.42 across 1,719 tickets).
- **Tender Realization Rate** = SUM(`amount`) from `pos_s08_tenders` ÷ COUNT(`tender_id`); Store s08 baseline is $11.73 ($19,496.24 across 1,662 records).
- **Line Item Yield** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) using `pos_s08_ticket_items` (4,187 items) and `pos_s08_tickets` (1,719 tickets); benchmark is 2.44 items/ticket.

## Status and Template Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `05:30` | Opening shift template start time in `shift_templates`. | Yes |
| `13:00` | Midday changeover shift template start time in `shift_templates`. | Yes |
| `Z_REPORT` | Completed EOD register closing audit in `pos_s08_z_reports` (38 rows). | Yes |
| `ACTIVE` | Operational register state during valid `register_sessions`. | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification queries must reference `pos_s08_z_reports` (38 records) and `sanitation_checks` directly.
- The `pos_s08_z_reports` operational window covers 2026-08-01 through 2026-08-19; 2026-08-20 closing checklists remain open until end-of-day register drop.
- Raw ticket count (`pos_s08_tickets`: 1,719) does not match tender transactions (`pos_s08_tenders`: 1,662) due to multi-tender transactions and split tender receipts.
- All store hours and schedule intervals run under timezone `America/Los_Angeles`.