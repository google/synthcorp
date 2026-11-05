# Back-Office Data Dictionary (`doc_cafe_back_office_data_dictionary.md`)

Snapshot as of `2026-08-01 04:00:00`: 35 total executed transactions across 94 schema tables.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Active Menu Catalog | The 16 rows in `menu_items` grouped under 4 `menu_lines` and linked to 16 `recipes` (25 `recipe_components`). |
| Initial Liability Load | The 60 `gift_cards` and 60 matching `gift_card_transactions` created on `2026-08-01`, plus 100 `loyalty_members` and 100 `loyalty_point_ledger` rows across 3 `loyalty_tiers`. |
| Supply Baseline | The 40 `ingredients` matched 1:1 with 40 `par_levels` and 40 `supplier_price_lists` across 6 `suppliers` (6 `supplier_contacts`) and 4 `storage_locations`. |
| Roster Baseline | The 14 `employees` (hired `2026-07-25`) mapped 1:1 to 14 `employee_job_roles` across 6 `job_roles` and 6 `shift_templates` (`05:30` to `06:00`). |
| Fixed Infrastructure | 2 `registers`, 15 `equipment` rows (acquired `2026-05-03`), 4 `service_vendors`, 4 `permits_licenses` (`2026-06-02`), 32 `gl_accounts`, 4 `cost_centers`, and 1 `bank_accounts` row. |

## 2. Metrics & Valuations

- **Menu Base Sum** = SUM price across 16 `menu_items` ($69.50 total, $4.34 average); `menu_item_price_history` holds 16 rows ($136.00 total, $8.50 average).
- **Modifier Add-On Average** = SUM price across 8 `modifier_options` in 3 `modifier_groups` ÷ 8 ($4.95 total, $0.62 average).
- **Gift Card Load Value** = SUM amount in `gift_card_transactions` ($2,150.00 across 60 rows; $35.83 average).
- **PO Extended Commitment** = SUM header total in `purchase_orders` ($1,111.80 across 2 orders on `2026-08-01`, $555.90 average), whereas the 9 `purchase_order_lines` sum unit values to $55.15 ($6.13 average).
- **Supplier Catalog Sum** = SUM unit price across 40 `supplier_price_lists` ($820.00 total, $20.50 average).
- **Budget Allocation** = SUM amount in `budget_lines` ($36,100.00 across 4 lines under 1 `budgets` row; $9,025.00 average).

## 3. Domain Population Encodings

| Domain Group | Populated Tables (Row Count) | Zero-Row Operational Tables | Counts in Live Aggregations |
| --- | --- | --- | --- |
| POS & Loyalty | `registers` (2), `menu_lines` (4), `menu_items` (16), `menu_item_price_history` (16), `modifier_groups` (3), `modifier_options` (8), `loyalty_tiers` (3), `loyalty_members` (100), `loyalty_rewards` (1), `loyalty_point_ledger` (100), `promotions` (1), `gift_cards` (60), `gift_card_transactions` (60) | `register_sessions`, `receipts`, `receipt_lines`, `receipt_line_modifiers`, `receipt_payments`, `receipt_voids`, `refunds`, `cash_drawer_counts`, `register_reconciliations`, `reward_redemptions`, `promotion_redemptions` | Static & opening balances only |
| Online & Catering | `delivery_partners` (2), `catering_accounts` (3) | `online_orders`, `online_order_items`, `delivery_dispatches`, `catering_orders`, `catering_order_items` | Partner/account lookup only |
| Supply & Equipment | `storage_locations` (4), `suppliers` (6), `supplier_contacts` (6), `ingredients` (40), `recipes` (16), `recipe_components` (25), `par_levels` (40), `supplier_price_lists` (40), `purchase_orders` (2), `purchase_order_lines` (9), `green_coffee_lots` (4, `2026-07-25`), `service_vendors` (4), `equipment` (15), `permits_licenses` (4) | `stock_counts`, `stock_movements`, `waste_log`, `goods_receipts`, `goods_receipt_lines`, `supplier_invoices`, `supplier_invoice_lines`, `roast_batches`, `roast_batch_inputs`, `cupping_sessions`, `grinder_calibrations`, `maintenance_work_orders`, `water_filter_changes`, `temperature_readings`, `sanitation_checks`, `health_inspections`, `inspection_findings`, `incident_reports` | Open POs & catalog only |
| People & Finance | `job_roles` (6), `employees` (14), `employee_job_roles` (14), `shift_templates` (6), `training_courses` (4), `pay_periods` (1, `2026-08-14`), `gl_accounts` (32), `cost_centers` (4), `bank_accounts` (1), `budgets` (1), `budget_lines` (4) | `shift_assignments`, `time_punches`, `break_records`, `time_off_requests`, `training_completions`, `payroll_runs`, `payroll_lines`, `payroll_deductions`, `tip_pools`, `tip_allocations`, `journal_entries`, `journal_lines`, `bank_transactions`, `card_settlements`, `ap_payments`, `marketing_campaigns`, `campaign_sends`, `customer_surveys`, `survey_responses`, all 7 `*_summary`/`*_variance`/`*_scorecard` tables | Budgets & roster only |

## 4. Reporting Caveats

- At `2026-08-01 04:00:00`, POS (`receipts`), online (`online_orders`), catering (`catering_orders`), and summary tables (`daily_sales_summary`, `daily_kpi_scorecard`) have 0 rows; sales queries return empty sets.
- `gift_card_transactions` ($2,150.00) and `loyalty_point_ledger` (100 rows) exist without corresponding `receipt_payments` (0 rows).
- `purchase_orders` totals $1,111.80, whereas `purchase_order_lines` unextended unit values sum to $55.15; `goods_receipts` and `supplier_invoices` have 0 rows.
- The single `pay_periods` record is dated `2026-08-14` with 0 `time_punches` and 0 `payroll_runs`.