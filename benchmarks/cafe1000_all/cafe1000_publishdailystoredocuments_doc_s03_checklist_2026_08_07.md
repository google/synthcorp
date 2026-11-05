# Store s03 Opening and Closing Operational Reference

Operational reference for store s03 checklists, POS settlement, drawer reconciliation, and sanitation audits across the operational window 2026-08-01 through 2026-08-07.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement printout stored in `pos_z_reports` and `pos_s03_z_reports`. |
| Register Session | Shift drawer assignment in `register_sessions` matching opening/closing counts. |
| Drawer Reconciliation | Variance balance between counted drawer cash and system expected cash in `register_reconciliations`. |
| Sanitation Check | Routine operational sanitation audit logged in `sanitation_checks` (112 total rows network-wide). |

## Bespoke Metrics & Formulas

- **Settlement Tender Variance** = SUM(`pos_s03_tenders.amount`) − SUM(`pos_s03_z_reports.total_amount`). Network-wide target is $0.00.
- **Drawer Discrepancy** = `cash_drawer_counts.closing_amount` − (`cash_drawer_counts.opening_amount` + `register_reconciliations.cash_sales_amount`).
- **Store s03 Ticket Item Average** = `pos_s03_ticket_items.amount` / `pos_s03_tickets.amount`, yielding an average ticket of $9.29 across 479 tickets ($4,451.96 total).
- **Sanitation Log Compliance** = COUNT(`sanitation_checks`) per store per date. Baseline threshold requires 2 logged routines per day.

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `pos_s03_z_reports` | Z-report end-of-day closing record (12 records for s03). | Yes |
| `pos_s03_tenders` | Register settlement tenders (458 records, $4,731.35 gross amount). | Yes |
| `pos_s03_tickets` | Completed guest checks (479 transactions, $4,451.96 gross revenue). | Yes |
| `pos_sync_errors` | Unresolved POS transaction sync batches (2 network records). | No |

## Reporting Caveats

- `pos_s03_z_reports` contains 12 closing records between 2026-08-01 and 2026-08-06; dates past 2026-08-06 lack settlement Z-reports.
- `store_tasks` and `store_task_completions` contain 0 records; opening and closing compliance queries must rely on `sanitation_checks`, `temperature_readings` (448 rows), and `register_sessions` (126 rows).
- 2026-08-07 food safety views show 0 records (`view_food_safety_log_summary_2026_08_07` = 0) as of simulation timestamp 15:30:00.
- POS line items (`pos_s03_ticket_items`: 1,072 rows, $4,580.00) exceed base tender amounts due to modifier adjustments and unapplied discounts.