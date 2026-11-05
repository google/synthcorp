# Store s01 Opening and Closing Checklist

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning procedure executed prior to the 05:30 shift template start; verifies equipment calibration and sanitation. |
| Z-Report | Final register settlement batch generated at closing, recorded in `pos_s01_z_reports` (51 runs). |
| Register Settlement | Balancing of tender receipts against drawer counts in `register_reconciliations` (324 records across 18 registers). |
| Sanitation Check | Daily routine logged in `sanitation_checks` (288 records between 2026-08-01 and 2026-08-18). |

## Bespoke Metrics

- **Register Variance** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_tickets.total_amount`); Store s01 processed $25,122.76 across 2,133 tenders against $23,576.02 across 2,199 tickets.
- **Grinder Calibration Tolerance** = Setting verified from `grinder_calibrations.setting_value`; acceptable dial-in range is strictly 15.0 to 38.0 (290 total calibration events).
- **Sanitation Routine Completion** = COUNT(`sanitation_checks.check_id`) per store-day; contributes to the 288 network sanitation checks.
- **Settlement Filing Rate** = COUNT(`pos_s01_z_reports.report_id`) ÷ completed closing shifts; 51 Z-reports filed between 2026-08-01 and 2026-08-17.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Zero-balance release / settlement reconciliation verified in audit daily views. | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification queries must derive execution directly from `pos_s01_z_reports` and `sanitation_checks`.
- Store s01 operates under timezone `America/Los_Angeles`; operational shift templates span 05:30 to 13:00.
- `pos_s01_z_reports` covers 2026-08-01 to 2026-08-17; no closing report exists for 2026-08-18 as of simulation timestamp 15:30:00.
- Item sales during opening/closing must reference `pos_s01_ticket_items` (5,382 rows, $24,271.05 gross amount, average ticket item $4.51).