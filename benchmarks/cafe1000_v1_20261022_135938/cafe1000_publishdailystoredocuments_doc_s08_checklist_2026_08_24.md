# Store s08 Opening and Closing Checklist Reference

Operational checklist rules covering daily opening procedures, register settlement verification, and sanitation routines for Store s08.

## Terminology

| Term | Definition |
| --- | --- |
| `Z-Report` | Final POS register daily closing summary (`pos_s08_z_reports`, 46 batches across 2026-08-01 to 2026-08-23). |
| `Opening Dial-in` | Morning espresso calibration record in `grinder_calibrations` prior to 05:30 shift open. |
| `Cash Reconciliation` | Matching physically counted drawer cash (`cash_drawer_counts`) to terminal expectations (`register_reconciliations`). |
| `Sanitation Check` | Scheduled operational cleanliness audit logged in `sanitation_checks` (384 system-wide events). |

## Bespoke Metrics

- **Drawer Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`. Threshold is $0.00; chain-wide `int_cash_variances` records 288 instances totaling -$37.00.
- **Store s08 Register Settlement** = SUM(`pos_s08_tenders.amount`). Evaluates to $24,440.75 across 1,989 transactions (ticket items total $23,638.30 across 5,225 items).
- **Average Ticket Value** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Store s08 realized $11.13 across 2,061 tickets.
- **Grinder Calibration Range** = `grinder_calibrations.setting_value`. Valid opening settings operate strictly between 15.0 and 38.0.

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `OPEN` | Active register session initiated at shift start (templates open at 05:30). | No |
| `PENDING_COUNT` | Session ended; awaiting physical drawer submission in `cash_drawer_counts`. | No |
| `RECONCILED` | Register closed; tender variance recorded in `register_reconciliations`. | Yes |
| `CLOSED_Z` | Daily settlement finalized; verified against `pos_s08_z_reports`. | Yes |

## Reporting Caveats

- All Store s08 event timestamps operate in `America/Los_Angeles` local time.
- `pos_s08_z_reports` contains 46 records through 2026-08-23; the active simulation day 2026-08-24 15:30:00 contains unclosed sessions without a Z-report.
- Standard task templates exist in `store_task_templates` (12 rows), but execution tables `store_tasks` and `store_task_completions` currently contain 0 rows.
- Morning shift template starts at 05:30 and afternoon shifts close at 13:00; entries logged outside shift windows require supervisor sign-off.