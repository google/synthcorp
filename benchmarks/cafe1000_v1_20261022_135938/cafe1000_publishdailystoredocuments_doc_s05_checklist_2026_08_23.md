# Store s05 Operational Checklist & Settlement Reference

Store s05 operates under timezone `America/Los_Angeles`, accumulating 1,885 tickets ($21,205.78), 1,826 tender events ($22,534.82), and 44 Z-reports from 2026-08-01 through 2026-08-22.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Dial-in | Calibration routine verifying grinder settings within the operating window of 15.0 to 38.0. |
| Register Settlement | End-of-day drawer balancing aligning physical counts against `pos_s05_z_reports`. |
| Sanitation Check | Shift hygiene routine logged across 368 chain records in `sanitation_checks`. |
| Z-Report | Final register session summary extracted into `pos_s05_z_reports` upon drawer close. |

## Operational Formulas and Metrics

- **Register Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Chainwide variance in `int_cash_variances` totaled -$34.00 across 270 audited counts.
- **Tender Reconciliation Delta** = `pos_s05_tenders.amount` − `pos_s05_z_reports.gross_amount`. Expected tolerance is $0.00 prior to manager sign-off.
- **Store s05 Ticket Average** = `pos_s05_tickets.amount` ÷ COUNT(`ticket_id`). Store baseline is $11.25 across 1,885 transactions.
- **Food Safety Holding Compliance** = `temperature_readings.temp_value` ≤ 40.0°F across the 1,473 chainwide logged checks.

## Status Encodings

| Stored value | Meaning | Settles register |
| --- | --- | --- |
| `ZREL` | Drawer session settled, Z-report generated and verified against tender batches. | Yes |
| `ACTIVE` | Register drawer currently open for live trade within scheduled shift templates. | No |
| `VARIANCE` | Reconciled count delta flagged in `int_cash_variances` requiring store manager review. | Yes |

## Reporting Caveats

- Database tables `store_tasks`, `store_task_completions`, and `fct_store_tasks` contain 0 rows; checklist audit queries must join `pos_s05_z_reports` and `sanitation_checks` directly.
- Store s05 POS data cut off at 2026-08-22, prior to the simulation timestamp of 2026-08-23 15:30:00.
- Shift assignments follow shift templates beginning at 05:30; ticket activity recorded prior to 05:30 represents pre-open system testing.
- Store s05 ticket gross ($21,205.78 across 1,885 tickets) excludes gratuity and adjustments captured in tenders ($22,534.82 across 1,826 tenders).