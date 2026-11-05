# Store s05 Operational Checklist & Register Settlement Reference

Store s05 operates in timezone `America/Los_Angeles` with 28 completed `pos_s05_z_reports` logged between 2026-08-01 and 2026-08-14, totaling 1,167 tickets and 1,125 tenders.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register settlement report in `pos_s05_z_reports`; exactly 2 generated per day for s05. |
| Cash Reconciliation | Audit matching physical count in `cash_drawer_counts` against `register_reconciliations` (270 network rows). |
| Opening Task Window | Shift preparation starting at 05:30 based on `shift_templates`. |
| Sanitation Check | Health verification routine recorded in `sanitation_checks` (240 network rows, 2026-08-01 to 2026-08-15). |

## 2. Settlement & Verification Metrics

- **Register Cash Variance** = `counted_amount` − `expected_amount` in `register_reconciliations`. Chain-wide variance logged at $-15.00 across 126 records in `int_cash_variances`.
- **Average Ticket Amount (s05)** = SUM(`ticket_total`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets`; equals $10.53 ($12,283.82 across 1,167 tickets).
- **Average Item Price (s05)** = SUM(`item_price`) ÷ COUNT(`item_id`) from `pos_s05_ticket_items`; equals $4.46 ($12,626.65 across 2,828 line items).
- **Tender-to-Ticket Ratio (s05)** = SUM(`amount` in `pos_s05_tenders`) ÷ SUM(`ticket_total` in `pos_s05_tickets`); evaluates to $12,954.38 ÷ $12,283.82 ($11.52 average tender).

## 3. Operational Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task compliance must be derived from `store_task_templates` (12 rows) joined to `sanitation_checks` and `register_sessions`.
- The opening shift begins at 05:30 per `shift_templates`; tickets registered prior to 05:30 indicate system test entries or maintenance.
- Equipment verification must be corroborated with `temperature_readings` (960 rows) and `grinder_calibrations` (range 16.0 to 38.0).
- POS tender volume ($12,954.38 across 1,125 tenders) exceeds ticket net totals ($12,283.82) due to tips and modifier adjustments recorded in `receipt_line_modifiers` (20,473 rows chain-wide).