# Operations Review — Week Ending 2026-08-14

## 1. Terminology

| Term | Definition |
| --- | --- |
| Counter Receipt | One row in `receipts` (3,165 total rows across 2026-08-01 to 2026-08-14; $39,625.19 gross). |
| Register Reconciliation | End-of-session verification in `register_reconciliations` paired 1:1 with `register_sessions` and `cash_drawer_counts` (28 rows each across 2 `registers`). |
| Weekly Filter Maintenance | Scheduled replacement logged in `water_filter_changes` (4 total rows across 2026-08-07 and 2026-08-14) for the espresso machine and ice machine (from 15 `equipment` rows). |
| Close Overview | Weekly summary view (`view_weekly_close_overview_2026_08_07` and `view_weekly_close_overview_2026_08_14`) aggregating period close metrics. |

## 2. Operational Metrics (2026-08-08 to 2026-08-14)

- **Weekly ZREL Counter Sales**: `receipt_count` = 1,483, `net_sales` = $19,296.22, and `tax_collected` = $1,640.58 for `week_start_date` `'2026-08-08'` to `week_end_date` `'2026-08-14'`.
- **Inventory Variance**: `total_variance_cost` = -$22,220.24 from `weekly_inventory_variance` (80 total rows across 2026-08-07 and 2026-08-14, derived from 80 `stock_counts` across 40 `ingredients`).
- **AP Settlement**: `ap_invoices_paid` = 14 in the review week (out of 28 total `ap_payments` and 28 `supplier_invoices` totaling $15,306.29; average $546.65).
- **Maintenance & Feedback**: `filters_changed` = 2 on 2026-08-14 (espresso machine and ice machine); `survey_responses_received` = 6 (out of 12 total `survey_responses` across 2 `customer_surveys`).

## 3. Status & View Encodings

| Stored value | Meaning | Counts toward net_sales |
| --- | --- | --- |
| `ZREL` | Released counter receipt (`v_member_zrel_count_view_*` / `view_member_zrel_count_*`). | Yes |
| `ZVOID` | Voided receipt (`receipt_voids`: 60 rows; tracked in `view_zvoid_count_*`). | No |

## 4. Reporting Caveats

- Daily audit view naming changed on 2026-08-08: 2026-08-01 through 2026-08-07 use `v_*_view_YYYY_MM_DD` (e.g., `v_void_count_view_2026_08_07`, `v_rem_pay_count_view_2026_08_07`), whereas 2026-08-08 through 2026-08-14 use `view_*_YYYY_MM_DD` (e.g., `view_zvoid_count_2026_08_08`, `view_rem_payment_count_2026_08_08`).
- `weekly_store_sales_summary` contains 2 rows with operational window 2026-08-01 to 2026-08-08 (`week_start_date`).
- `receipt_payments` (3,007 rows, $42,242.94) exceeds `receipts` gross ($39,625.19) due to tips and gift card activity (`gift_card_transactions`: 254 rows, $5,701.55) and excludes 60 `receipt_voids`.
- `bank_transactions` (16 rows, $48,530.68) extend to 2026-08-15, one day past the 2026-08-14 register reconciliation cutoff.