# Store s05 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening shift | Shift window beginning at 05:30 per `shift_templates` (9 shift templates defined). |
| Z-Report | End-of-day register settlement generated in `pos_s05_z_reports` (52 records total). |
| Drawer count | Shift cash audit recorded in `cash_drawer_counts` (486 records network-wide). |
| Sanitation check | Scheduled hygiene routine logged in `sanitation_checks` (432 records network-wide). |
| Task template | Operational checklist definitions stored in `store_task_templates` (12 templates). |

## 2. Settlement and Compliance Metrics

- **Register Settlement Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_tickets.total_amount`). For s05, tenders sum to $27,828.36 across 2,171 records vs. $26,196.34 across 2,244 tickets.
- **Average Ticket Value** = SUM(`pos_s05_tickets.amount`) / COUNT(`pos_s05_tickets.id`). Baseline for s05 is $11.67 over 2,244 tickets.
- **Item Ticket Average** = SUM(`pos_s05_ticket_items.amount`) / COUNT(`pos_s05_ticket_items.id`). Baseline for s05 is $4.56 over 5,903 item records.
- **Cash Discrepancy Baseline** = `variance_amount` from `int_cash_variances` (network gross $-37.00 across 342 entries, average $-0.11 per occurrence).

## 3. Reporting Caveats

- Tables `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` contain 0 rows; checklist verification queries must query `sanitation_checks`, `cash_drawer_counts`, and `register_reconciliations` directly.
- `pos_s05_z_reports` covers 2026-08-01 through 2026-08-26 (52 settlements); closing settlement for the current simulation date (2026-08-27 15:30:00) has not yet run.
- Sanitation checks and morning opening validations join against `equipment` (120 rows) and `grinder_calibrations` (434 rows), not task logging tables.
- `pos_s05_tenders` Gross Revenue ($27,828.36) exceeds `pos_s05_tickets` ($26,196.34) by $1,632.02 due to non-ticket drawer settlements and payment adjustments.