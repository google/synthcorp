# Store s05 Opening and Closing Checklist Reference

Operational checklist tracking, register settlement verification, and sanitation routines for Store s05 across the 2026-08-01 to 2026-08-17 operating window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement verification stored in `pos_s05_z_reports` (32 records for Store s05, spanning 2026-08-01 to 2026-08-16). |
| Drawer Count | Physical cash audit recorded in `cash_drawer_counts` (306 chain-wide records) during opening and closing balancing. |
| Register Session | Terminal operational session tracked in `register_sessions` (306 rows) and reconciled in `register_reconciliations`. |
| Sanitation Check | Health and food safety routine logged in `sanitation_checks` (272 records) and `temperature_readings` (1,088 records). |
| Task Template | Standardized checklist workflow definition stored in `store_task_templates` (12 configured templates). |

## 2. Settlement & Verification Metrics

- **Store s05 Average Ticket** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets`. Ground-truth baseline is $10.55 across 1,350 tickets ($14,238.30 gross).
- **Store s05 Item Average** = SUM(`item_price`) ÷ COUNT(`ticket_item_id`) from `pos_s05_ticket_items`. Baseline is $4.49 across 3,260 items ($14,626.05 gross).
- **Store s05 Tender Average** = SUM(`amount`) ÷ COUNT(`tender_id`) from `pos_s05_tenders`. Baseline is $11.55 across 1,304 tenders ($15,056.34 gross).
- **Settlement Tender Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_tickets.total_amount`). Reconciles to +$818.04 ($15,056.34 tender total versus $14,238.30 ticket total).

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification queries must validate store routines using `pos_s05_z_reports` (32 runs) and `sanitation_checks` (272 rows).
- Store s05 Z-reports cover 2026-08-01 through 2026-08-16, reflecting exactly 2 settlement runs per operating day across the 16 recorded days.
- Shift scheduling windows in `shift_templates` (9 templates) span 05:30 (earliest opening check) to 13:00 (midday handoff/closing preparation).
- System-wide `cash_drawer_counts` (306 rows) match 1:1 with `register_sessions` (306 rows) and `register_reconciliations` (306 rows) across 18 terminal units in `registers`.