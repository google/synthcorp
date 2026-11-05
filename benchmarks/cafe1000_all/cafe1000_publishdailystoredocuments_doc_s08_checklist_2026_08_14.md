# Store s08 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Opening Shift | Morning prep window beginning at 05:30 per `shift_templates`. |
| Z-Report | End-of-day register settlement record in `pos_s08_z_reports` (26 rows, 2026-08-01 to 2026-08-13). |
| Drawer Reconciliation | Cash count verification record stored in `register_reconciliations` (252 system rows). |
| Sanitation Check | Routine hygiene audit logged in `sanitation_checks` (224 system rows, 2026-08-01 to 2026-08-14). |

## Bespoke Metrics and Formulas

- **Store s08 Register Settlement Net Amount** = SUM(`pos_s08_tenders.amount`) across all tenders for store s08. Ground-truth total is $12,513.69 across 1,119 records against ticket gross $11,742.09 across 1,159 records in `pos_s08_tickets`.
- **Store s08 Item Level Revenue** = SUM(`pos_s08_ticket_items.amount`). Evaluates to $12,104.85 across 2,732 line items (average ticket item $4.43).
- **Cash Drawer Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`, aggregated in `int_cash_variances` (network-level total is $-16.00 across 108 records, average $-0.15).
- **Sanitation Monitoring Density** = COUNT(`sanitation_checks.check_id`) paired with COUNT(`temperature_readings.reading_id`). Evaluated against 224 sanitation checks and 896 temperature reading rows.

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows despite 12 definitions in `store_task_templates`; checklist verification must query `pos_s08_z_reports`, `register_reconciliations`, and `sanitation_checks` directly.
- `pos_s08_z_reports` contains exactly 26 records terminating on 2026-08-13; register settlements cannot be reconciled via POS Z-reports for 2026-08-14.
- `view_food_safety_log_summary` returns 0 rows on both 2026-08-07 and 2026-08-13, representing gaps in automated sanitation summary reporting.
- Opening shift audit logs align to `shift_templates` starting at 05:30; 852 total records exist across `shift_assignments` and `time_punches`.