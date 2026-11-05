# Store s08 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning operational verification: shift start at `05:30`, initial drawer count in `cash_drawer_counts`, and sanitation baseline. |
| Register Settlement | End-of-day register balancing matching `pos_s08_tenders` to `pos_s08_z_reports` and `register_reconciliations`. |
| Sanitation Routine | Periodic line checks recorded in `sanitation_checks` and equipment temperature logs in `temperature_readings`. |
| Z-Report Run | Final daily settlement closing register sessions; Store s08 generated 34 `pos_s08_z_reports` across 2026-08-01 to 2026-08-17. |

## 2. Metric Formulas & Thresholds

- **Daily POS Variance ($)** = SUM(`pos_s08_tenders.amount`) − SUM(`pos_s08_z_reports.total_amount`). Target is $0.00; Store s08 totals $17,113.32 tendered against $16,002.27 ticket sales.
- **Drawer Settlement Discrepancy** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount` from `register_reconciliations`. Flags if `ABS(variance) > 0.00`.
- **Sanitation Routine Completion Rate** = COUNT(`sanitation_checks.check_id`) ÷ scheduled checks. Target is 100% daily across store opening/closing windows.
- **Grinder Calibration Variance** = Measured grind setting from `grinder_calibrations.setting_value`. Valid operating range strictly between 15.0 and 38.0.

## 3. Register Settlement & Task Status Encodings

| Stored value | Meaning | Counts as Valid Settlement |
| --- | --- | --- |
| `Z_CLOSED` | Session closed, Z-report generated in `pos_s08_z_reports` (34 batches). | Yes |
| `RECONCILED` | Balanced drawer count matching register journal in `register_reconciliations`. | Yes |
| `VARIANCE_FLAG` | Cash drawer discrepancy logged in `int_cash_variances` (180 total records). | Yes |
| `OPEN` | Active unclosed register session in `register_sessions` (324 total records). | No |

## 4. Reporting Caveats

- `pos_s08_tickets` captures 1,527 tickets ($16,002.27 gross revenue, $10.48 average ticket) covering 2026-08-01 through 2026-08-17; transactions on 2026-08-18 remain in active `register_sessions`.
- Do not compute store daily gross from `pos_s08_ticket_items` ($16,505.20 across 3,686 rows) without subtracting item discounts recorded in `pos_discounts_raw`.
- Automated checklist tasks in `store_tasks` and `store_task_completions` show 0 rows; checklist completion audits must derive strictly from `sanitation_checks` (288 rows) and `pos_s08_z_reports` (34 rows).