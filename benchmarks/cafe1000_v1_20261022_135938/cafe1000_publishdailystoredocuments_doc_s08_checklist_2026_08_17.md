# Store s08 Operational Checklist & Settlement Reference

Operational window 2026-08-01 to 2026-08-16: 1,436 tickets ($15,005.43), 1,388 tenders ($16,031.70), and 32 Z-reports recorded for store s08.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Dial-in Routine | Morning grinder calibration logged in `grinder_calibrations` (operating range: 15.0 to 38.0). |
| Register Settlement | Shift closeout reconciling `pos_s08_tenders` to physical drawer counts in `cash_drawer_counts`. |
| Z-Report | Final end-of-day register closure record in `pos_s08_z_reports` generated per terminal session. |
| Sanitation Check | Routine hygiene audit recorded in `sanitation_checks` prior to store opening and post-close. |

## 2. Settlement & Compliance Metrics

- **Register Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Network tracked in `int_cash_variances` (162 records, total $-15.00, average $-0.09).
- **Z-Report Settlement Gross** = SUM(`pos_s08_z_reports.gross_sales`). Store s08 logged 32 Z-reports across 2026-08-01 through 2026-08-16.
- **Tender Realization** = SUM(`pos_s08_tenders.amount`). Store s08 cleared 1,388 tender transactions totaling $16,031.70 (average $11.55).
- **Ticket Item Density** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Store s08 baseline: 3,458 items across 1,436 tickets (2.41 items/ticket, average item price $4.47).

## 3. Status Encodings

| Stored value | Meaning | Settled in Reporting |
| --- | --- | --- |
| `CLOSED` | Shift ended, drawer counted, and Z-report generated. | Yes |
| `RECONCILED` | Drawer balance verified against terminal tenders in `register_reconciliations`. | Yes |
| `OPEN` | Active register session in `register_sessions`. | No |
| `PENDING` | Checklist routine incomplete or unverified by shift lead. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task validation must query `sanitation_checks` (272 network rows) and `cash_drawer_counts` (306 network rows).
- Dedicated traffic tables `hourly_traffic_s08_wk1` through `hourly_traffic_s08_wk4` contain 0 rows; traffic queries must aggregate from `pos_s08_tickets`.
- Pos export pipelines through simulation cutoff (2026-08-17 15:30:00) contain store s08 Z-reports only through 2026-08-16.