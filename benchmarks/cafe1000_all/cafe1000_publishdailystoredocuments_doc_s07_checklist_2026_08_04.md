# Store s07 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning verification sequence prior to 05:30 shift start logging grinder calibrations and drawer banks. |
| Z-Report | Terminal end-of-day register settlement record balancing tender lines against drawer cash. |
| Sanitation Routine | Scheduled hygiene log verified daily in `sanitation_checks` and `temperature_readings`. |
| Register Reconciliation | Shift-close audit in `register_reconciliations` matching `cash_drawer_counts` against system tenders. |

## Metric Formulas and Thresholds

- **Drawer Variance** = `cash_counted` − `expected_cash` from `cash_drawer_counts`; target threshold is exactly $0.00.
- **Grinder Calibration Range** = `calibration_setting` from `grinder_calibrations`; operational bounds are 18.0 to 38.0.
- **Average Ticket Value** = SUM(`ticket_amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets`; s07 baseline is $9.12 ($2,298.63 across 252 records).
- **Average Item Price** = SUM(`item_price`) ÷ COUNT(`item_id`) from `pos_s07_ticket_items`; s07 baseline is $4.28 ($2,373.00 across 554 records).

## Status Encodings

| Stored Value | Meaning | Counts as Valid Settlement |
| --- | --- | --- |
| `RECONCILED` | Register balanced against Z-report in `register_reconciliations` | Yes |
| `OPEN` | Unclosed session in `register_sessions` | No |
| `PASSED` | Verified hygiene standard in `sanitation_checks` | Yes |
| `FAILED` | Out-of-spec checklist item requiring remediation | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification queries must derive completion from `pos_s07_z_reports`, `sanitation_checks`, and `register_reconciliations`.
- `pos_s07_z_reports` contains 6 records covering 2026-08-01 to 2026-08-03; 2026-08-04 settlement is open as of 15:30:00.
- All store s07 operational records evaluate under the `America/Los_Angeles` timezone with opening shift templates starting at 05:30.
- `pos_s07_tenders` ($2,470.91 across 243 rows) exceeds `pos_s07_tickets` ($2,298.63 across 252 rows) due to included gratuity and tender-level adjustments.