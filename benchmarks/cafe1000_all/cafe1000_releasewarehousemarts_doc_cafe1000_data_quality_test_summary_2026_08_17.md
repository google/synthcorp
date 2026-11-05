# Data Quality Test Summary Report

Data quality validation state across staging, dimensions, facts, and marts as of 2026-08-17 15:00:00 across 227 warehouse models (`wh_model_registry`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Test Execution | A single dbt/engine audit result recorded in `wh_test_results` (1,135 rows logged across 2,821 model runs in `wh_model_runs`). |
| POS Sync Error | Staging failure record in `pos_sync_errors` (8 rows logged) preventing raw POS ticket ingestion. |
| Quality Hold | Quarantine status in `quality_holds` (0 active rows); blocks lot allocation to `finished_goods_inventory`. |
| Unreconciled Payout | Third-party delivery delivery discrepancy tracked in external audit feeds (`ext_dd_reconciliation_*`, `ext_ue_reconciliation_*`). |

## 2. Bespoke Metric Formulas and Thresholds

- **POS Ticket Balance Discrepancy** = `pos_tenders.tender_amount` − `pos_ticket_items_raw.line_total` + `pos_discounts_raw.discount_amount`. Threshold: must equal $0.00 per completed ticket.
- **Cash Drawer Variance** = `bb_tbl_drawer_count.counted_cash` − `bb_tbl_drawer.expected_cash`. Threshold: absolute variance > $0.00 flags `int_cash_variances` (162 rows, total $-15.00).
- **Inventory Reconciliation Residual** = SUM(`fct_inventory_movements.quantity`) − `fct_stock_counts.counted_qty`. Evaluated across 64 stock counts.
- **Wholesale Order Invoice Match** = `wholesale_orders.order_total` − `wholesale_invoices.invoice_total`. Strict zero tolerance across 155 orders ($46,500.00).

## 3. Status Code and Entity Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Inactive/released loyalty member status verified in daily views (`view_member_zrel_count_*`). | No |
| `dim_status_code` (8 values) | Canonical dimension tracking entity lifecycle states across facts. | Yes |
| `pos_voids_raw` (223 rows) | Cancelled store register line items before drawer close. | No |
| `receipt_voids` (255 rows) | Voided point-of-sale customer receipts. | No |

## 4. Reporting Caveats

- Out of 18 registered data sources and 18 data pipelines, `data_quality_rules` and `data_quality_results` hold 0 rows; all 1,135 audit outcomes reside exclusively in `wh_test_results`.
- Staging tender coverage is split: `stg_pos_tenders` contains 0 rows while raw `pos_tenders` holds 10,967 rows and downstream `fct_tenders` retains 6,171 rows.
- Delivery reconciliations for 2026-08-19 and 2026-08-26 contain 0 rows; active checks cover only 2026-08-05 and 2026-08-12 (20 rows each for DoorDash and UberEats).
- `fct_store_tasks` and `fct_franchise_daily_sales` contain 0 rows in analytical facts despite 192 rows residing in operational `franchise_daily_sales_reports`.