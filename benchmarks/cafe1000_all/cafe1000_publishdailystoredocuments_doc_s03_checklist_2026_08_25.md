# Store s03 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning verification logged before 05:30 trade (grinder calibration, food safety temps, drawer float). |
| Z-Report Settlement | Register end-of-day reconciliation balancing tender totals against terminal sales in `pos_s03_z_reports`. |
| Sanitation Check | Routine facility, surface, and food contact station cleaning logged in `sanitation_checks`. |
| Cash Variance | Discrepancy between counted drawer cash and calculated register expectation in `cash_drawer_counts`. |

## 2. Metrics

- **Register Settlement Variance** = `total_tender_amount` − `net_sales` read from `pos_s03_z_reports`; must equal 0.00 at closing settlement.
- **Grinder Dial-In Target** = `grind_size_setting` in `grinder_calibrations`; must sit between 15.0 and 38.0 during morning opening checklist.
- **Drawer Balance Accuracy** = `actual_counted_amount` − `expected_system_amount` from `cash_drawer_counts`; triggers audit if `ABS(variance) > 5.00`.
- **Daily Temperature Compliance** = COUNT(`temperature_readings`) per store day; requires logs to meet food safety standards before service.

## 3. Status Encodings

| Stored value | Meaning | Counts toward checklist compliance |
| --- | --- | --- |
| `RECONCILED` | Register totals match tender collection; batch settled successfully. | Yes |
| `VERIFIED` | Manager verified opening float, temp logs, or equipment dial-in. | Yes |
| `OVER_SHORT` | Cash count deviates from POS expected drawer total; flagged in review. | No |
| `PENDING` | Shift open or register active; checklist tasks not yet finalized. | No |

## 4. Operational Baselines (Store s03)

- Store s03 completed 1,963 tickets ($22,395.50 gross, $11.41 avg ticket) and 5,085 line items ($23,042.00 gross) from 2026-08-01 through 2026-08-24.
- Total recorded s03 tender settlements equal 1,889 transactions ($23,736.67 gross) across 48 settled `pos_s03_z_reports`.
- Chainwide operational tables reflect 450 `cash_drawer_counts`, 450 `register_reconciliations`, 400 `sanitation_checks`, and 1,601 `temperature_readings`.

## 5. Reporting Caveats

- All timestamps evaluate in `America/Los_Angeles`; opening shifts start at 05:30 per `shift_templates`.
- `pos_s03_z_reports` contains 48 records covering 2026-08-01 through 2026-08-24 (2 z-reports daily); 2026-08-25 closing reports are unposted as of 15:30:00 simulation time.
- Tables `store_tasks` and `store_task_completions` contain 0 rows; task compliance relies directly on `sanitation_checks`, `grinder_calibrations`, and `register_reconciliations`.
- Shift compensation ratios and cash variances must be joined to `int_cash_variances` (306 rows) for net variance reporting.