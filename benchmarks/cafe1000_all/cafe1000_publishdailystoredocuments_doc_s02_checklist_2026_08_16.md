# Store s02 Opening and Closing Reference

## Terminology

| Term | Definition |
| --- | --- |
| Grinder Dial-in | Morning equipment calibration logged in `grinder_calibrations` (recorded values 16.0 to 38.0). |
| Z-Report | Final end-of-day register settlement record in `pos_s02_z_reports` (45 rows, 2026-08-01 to 2026-08-15). |
| Register Session | Active terminal drawer session (`register_sessions`, 288 rows systemwide) across scheduled shifts (05:30 to 13:00). |
| Sanitation Check | Food safety and station hygiene verification logged in `sanitation_checks` (256 rows systemwide). |

## Operational Metrics and Thresholds

- **Grinder Calibration Setting**: `grinder_calibrations.setting` must register between 16.0 and 38.0 during opening shift setup.
- **Drawer Cash Variance**: `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; threshold is $0.00 (system aggregate variance totals -$6.00 across 144 rows in `int_cash_variances`).
- **Tender Settlement Ratio**: SUM(`pos_s02_tenders.amount`) ÷ SUM(`pos_s02_tickets.total_amount`); store s02 totals $20,656.17 across 1,812 tenders against $19,525.36 across 1,886 tickets.
- **Refrigeration Temperature**: `temperature_readings.temp_value` across 1,024 recorded checks; must be completed prior to opening verification.

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `ZREL` | Zero-relevance non-revenue loyalty scan (`view_member_zrel_count_...`) | No |
| `COMPLETED` | Fully settled POS receipt transaction | Yes |
| `VOID` | Voided transaction logged in `receipt_voids` (240 rows) | No |
| `RECONCILED` | Balanced drawer count matching register settlement | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist auditing must query `sanitation_checks` (256 rows) and `pos_s02_z_reports` (45 rows).
- `pos_s02_z_reports` records conclude on 2026-08-15; checklist settlement records for 2026-08-16 are open as of the 15:30:00 simulation cutoff.
- Store s02 operates in `America/Los_Angeles`; UTC timestamp conversion shifts the 05:30 opening shift into the prior calendar day.
- Store s02 has 1,886 tickets vs. 1,812 tenders; do not assume 1:1 parity without excluding non-tendered voids and refunds (32 rows).