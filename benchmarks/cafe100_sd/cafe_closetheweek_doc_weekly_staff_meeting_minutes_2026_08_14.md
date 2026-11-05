# Staff Meeting Minutes — Week Ending 2026-08-14 16:00:00

## 1. Operational Terminology

| Term | Definition |
| --- | --- |
| Weekly Close Window | `2026-08-08` through `2026-08-14`, tracked in `view_weekly_close_overview_2026_08_14` and the second row of `weekly_store_sales_summary` (`week_start_date = '2026-08-08'`). |
| Dial-In Range | Target extraction time in `grinder_calibrations`, bounded strictly between `26.0` and `30.0` seconds across 30 logged calibrations. |
| Sanitation Audit | Twice-daily check logged in `sanitation_checks` (28 total rows across 14 days from `2026-08-01` to `2026-08-14`). |
| Opening Shift Template | Shifts in `shift_templates` (6 templates total) with start times between `05:30` and `06:00`. |

## 2. Weekly Performance & Metric Rules

- **Weekly Receipt Count** = 1,483 transactions in `receipts` for `2026-08-08`..`2026-08-14` (out of 3,165 cumulative receipts totaling $39,625.19 gross, $12.52 average ticket).
- **Weekly Net Sales & Tax** = `net_sales` of $19,296.22 and `tax_collected` of $1,640.58 in `weekly_store_sales_summary` for `week_start_date = '2026-08-08'` and `week_end_date = '2026-08-14'`.
- **Total Variance Cost** = `SUM(variance_cost)` in `weekly_inventory_variance` (40 ingredients counted per week; 80 rows total across `2026-08-07` and `2026-08-14`), recording `-$22,220.24` for the week ending `2026-08-14` (compared to `-$13,526.66` in `view_weekly_close_overview_2026_08_07`).
- **AP Invoices Paid** = 14 payments in `ap_payments` during the week (28 cumulative rows totaling $15,306.29 across `2026-08-07` and `2026-08-14`, matching 28 `supplier_invoices`).
- **Maintenance & Feedback** = `filters_changed` equals 2 rows in `water_filter_changes` for the week (4 cumulative across `2026-08-07` and `2026-08-14`); `survey_responses_received` equals 6 rows in `survey_responses` (12 cumulative across 2 `customer_surveys`).

## 3. Daily Audit View Encodings

| View / Table Pattern | Meaning | Counts in Weekly Close |
| --- | --- | --- |
| `v_*_view_2026_08_01` .. `07` | Week 1 daily audit views (`v_void_count_view_*`, `v_rem_pay_count_view_*`, `v_member_zrel_count_view_*`). | No (Week 1 only) |
| `view_*_2026_08_08` .. `14` | Week 2 daily audit views (`view_zvoid_count_*`, `view_rem_payment_count_*`, `view_member_zrel_count_*`). | Yes (Week 2) |
| `health_inspections` / `inspection_findings` | 1 inspection on `2026-08-10` yielding 3 findings logged on `2026-08-11`. | Yes (Compliance) |

## 4. Reporting Caveats

- Daily audit view names changed schema on `2026-08-08` (e.g., `v_void_count_view_*` became `view_zvoid_count_*`); union both naming patterns when querying full 14-day histories.
- `payroll_runs`, `payroll_lines`, and `payroll_deductions` have 0 rows for the `pay_periods` record on `2026-08-14`, whereas `tip_pools` (14 rows, $5,263.26) and `tip_allocations` (55 rows, $5,263.27) are posted daily and differ by $0.01 due to rounding.
- `__snapshot_receipt_lines_v1` holds 3,240 rows ($13,807.00); live `receipt_lines` holds 6,198 rows ($27,096.50) plus 6,476 `receipt_line_modifiers` ($3,344.50).
- `bank_transactions` (16 rows, $48,530.68) includes settlement dates up to `2026-08-15`.