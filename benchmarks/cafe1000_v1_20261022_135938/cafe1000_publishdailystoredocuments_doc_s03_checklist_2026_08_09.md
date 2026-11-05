# Store s03 Opening and Closing Checklist

## Terminology

| Term | Definition |
| --- | --- |
| Opening Routine | Shift initialization starting at 05:30 America/Los_Angeles; verifies registers and opening sanitation. |
| Z-Report Settlement | POS end-of-day register terminal settlement recorded in `pos_s03_z_reports` (16 stored records). |
| Register Session | Active terminal session in `register_sessions` linked to physical POS units in `registers`. |
| Sanitation Check | Food safety and cleanliness log entries recorded in `sanitation_checks` (144 network-wide rows). |

## Metric Formulas and Thresholds

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; threshold is $0.00 (`rpt_cash_variance_daily` reports $0.00 across 8 store-days; network net variance is -$1.00 across 18 rows in `int_cash_variances`).
- **Store s03 Tender Settlement** = SUM(`pos_s03_tenders.amount`); Store s03 total is $6,552.95 across 617 tender records.
- **Store s03 Ticket Sales** = SUM(`pos_s03_tickets.amount`); Store s03 total is $6,154.93 across 643 tickets (average ticket $9.57).
- **Sanitation Log Compliance** = COUNT(`sanitation_checks.check_id`) per store-day; network tracks 144 records between 2026-08-01 and 2026-08-09.

## Status Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `ZREL` | Settlement batch released and validated in reconciliation audit | Yes |
| `OPEN` | Active register session or in-progress checklist task | No |
| `CLOSED` | Completed register shift with final drawer count entered | Yes |
| `RECONCILED` | Register settlement balanced against physical cash count | Yes |

## Reporting Caveats

- Tables `store_tasks` and `store_task_completions` currently contain 0 rows; operational verification relies on `pos_s03_z_reports` (16 rows), `register_reconciliations` (162 rows chain-wide), and `sanitation_checks` (144 rows).
- Shift start times are grounded in `shift_templates` spanning 05:30 to 13:00 under the `America/Los_Angeles` timezone.
- POS terminal exports for Store s03 span 2026-08-01 through 2026-08-08; reports queried after this window default to staging or upstream intraday feeds.
- Store s03 tender gross ($6,552.95) exceeds ticket gross ($6,154.93) due to tip line processing and card over-tenders recorded in POS session batches.