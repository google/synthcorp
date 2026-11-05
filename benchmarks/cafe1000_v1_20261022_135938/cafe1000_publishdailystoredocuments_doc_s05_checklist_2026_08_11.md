# Store s05 Opening and Closing Checklist Reference

Operational checklist execution and register settlement standards for store s05 (America/Los_Angeles timezone), covering 2026-08-01 through 2026-08-11.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Dial-in | Calibrating grinders (16.0–38.0 range) and logging baseline equipment parameters prior to shift start (05:30 template). |
| Z-Report | Final end-of-day register settlement balancing tender totals against card processor batches and drawer cash (`pos_s05_z_reports`). |
| Sanitation Check | Daily routine log across prep surfaces, sanitizing sinks, and food contact zones (`sanitation_checks`). |
| Cash Reconciliation | Comparison of counted physical cash drawer balances against expected net sales (`register_reconciliations`). |

## Bespoke Metrics & Thresholds

- **Register Settlement Variance** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. Store network total cash variance ran at -$20.00 across 54 tracked events in `int_cash_variances`.
- **Z-Report Tender Alignment** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_z_reports.total_amount`). Over 20 Z-reports, pos_s05 logged 808 tenders totaling $8,752.75 against 838 tickets totaling $8,305.07.
- **Sanitation Compliance Rate** = COUNT(`sanitation_checks.id`) ÷ target check cycles (16 per store across 11 days). System recorded 176 total checks across 20 stores.
- **Cold Chain Hold Threshold** = `temperature_readings.temp_value` must not exceed 40.0°F across refrigeration units (704 total logs captured system-wide).

## Checklist Status & Shift Encodings

| Stored value | Meaning | Counts toward audit pass |
| --- | --- | --- |
| `05:30` | Opening shift assignment template start time. 9 active shift templates. | Yes |
| `13:00` | Mid-day turnover / closing shift assignment template start time. | Yes |
| `Z_CLOSED` | Completed register session with posted Z-report (20 records for s05). | Yes |
| `VARIANCE_FLAG` | Net reconciliation variance ≠ $0.00 flagged for store review. | No |

## Reporting Caveats

- `pos_s05_z_reports` contains 20 reports covering 2026-08-01 to 2026-08-10; closing records for 2026-08-11 do not generate until register shutdown.
- Physical drawer counts in `cash_drawer_counts` (198 session rows) do not include external card processor transactions ($76,239.31 across 6,625 system-wide transactions).
- Table `store_tasks` has 0 rows; task compliance reporting must join `sanitation_checks` (176 rows) and `store_task_templates` (12 rows).
- Opening grinder calibration checks must fall strictly within the observed 16.0 to 38.0 operating boundary in `grinder_calibrations`.