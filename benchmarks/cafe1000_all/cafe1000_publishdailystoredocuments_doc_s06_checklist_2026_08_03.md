# Store s06 Opening and Closing Checklist Operational Reference

Store s06 operational log through 2026-08-03 15:30:00: 170 tickets ($1,495.70), 365 ticket items ($1,556.25), 162 tender payments ($1,588.28), and 4 Z-reports covering 2026-08-01 through 2026-08-02.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Float | Morning drawer count logged in `cash_drawer_counts` aligned to the 05:30 shift template. |
| Z-Report | Register settlement close recorded in `pos_s06_z_reports` (4 store rows) and `pos_z_reports` (31 network rows). |
| Grinder Calibration | Morning espresso calibration record in `grinder_calibrations` (observed range 18.0 to 35.0 seconds). |
| Sanitation Check | Daily facility sanitation verification logged in `sanitation_checks` (48 network rows, 2026-08-01 to 2026-08-03). |

## 2. Settlement and Operational Metrics

- **Tender Variance** = SUM(`pos_s06_tenders.amount`) [$1,588.28 across 162 rows] − SUM(`pos_s06_tickets.total`) [$1,495.70 across 170 rows].
- **Register Drawer Reconciliation** = `cash_drawer_counts` closing count minus opening count, validated against `register_reconciliations` (54 network records).
- **Average Item Basket** = COUNT(`pos_s06_ticket_items.item_id`) [365] ÷ COUNT(`pos_s06_tickets.ticket_id`) [170], evaluating to 2.15 items per ticket.
- **Card Settlement Capture** = Total card processing volume read from `card_settlements` ($468.55 across 24 settled batches).

## 3. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification relies on the 12 templates in `store_task_templates` and physical logs in `sanitation_checks` and `grinder_calibrations`.
- POS Z-reports for store s06 currently cover only 2026-08-01 through 2026-08-02; 2026-08-03 closing reports remain open until end-of-day settlement.
- View `view_food_safety_log_summary` contains 2 rows on 2026-08-01, 1 row on 2026-08-02, and 1 row on 2026-08-03; queries must not assume fixed log row counts per date.
- Two transactions generated errors in `pos_sync_errors`; check this table when tender sums diverge from ticket sales.