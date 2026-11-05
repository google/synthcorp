# Data Quality Test Summary Report

Audit of data integrity, null-constraint validations, referential checks, and reconciliation across the warehouse as of 2026-08-10 15:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Reconciliation Variance | Imbalance between upstream source logs and loaded warehouse facts. |
| Model Registry | dbt/warehouse catalog tracking 227 models across 16 raw sources. |
| Snapshot Registry | Table tracking SCD Type 2 history across 10 monitored dimension tables. |
| Sync Error | POS terminal ingestion failure captured in `pos_sync_errors` (3 total logged). |

## 2. Metric Formulas and Thresholds

- **POS Raw-to-Fact Coverage**: `COUNT(fct_receipts.receipt_id)` ÷ `COUNT(receipts.receipt_id)`. Active operational window contains 1,534 fact rows out of 7,623 raw receipts.
- **Tender Imbalance**: `SUM(receipt_payments.amount)` − `SUM(receipts.total_amount)`. Current imbalance is $80,224.08 − $75,581.23 = +$4,642.85 across 7,340 payment records.
- **Model Test Execution Rate**: `COUNT(wh_test_results.id)` ÷ `COUNT(wh_model_runs.run_id)`. Threshold is 1.00; current execution rate is 0.00 (0 test results across 368 model runs).
- **Wholesale Invoice Line Integrity**: `COUNT(wholesale_invoice_lines.line_id)` vs `COUNT(wholesale_order_lines.line_id)`. Audit ratio is 153 invoice lines ($9,180.00) to 138 order lines ($8,280.00).

## 3. Status Encodings

| Stored Value | Meaning | Verified in Audit |
| --- | --- | --- |
| `ACTIVE` | Operational store or account in `dim_store` / `dim_customer`. | Yes |
| `CLOSED` | Decommissioned store location; retained for historical referential checks. | Yes |
| `PENDING` | Order or delivery initiated but awaiting fulfillment settlement. | Yes |
| `ZREL` | Zero-balance loyalty member state tracked in daily reconciliation views. | Yes |

## 4. Reporting Caveats

- Departmental analytical marts (`fin_mart_*`, `ops_mart_*`, `mkt_mart_*`) currently contain 0 rows; queries must source directly from `int_*` or `fct_*` models.
- `dim_store` contains 21 rows while `stores` contains 20 rows, reflecting an unmapped system row for corporate overhead.
- Active fact tables (`fct_receipts`, `fct_tenders`) contain only 2 days of transactions (2026-08-08 to 2026-08-09); earlier periods reside in monthly partitions (`fct_receipts_2026_05` through `fct_receipts_2026_07`, 6,123 rows each).
- Automated test logging is unpopulated (`wh_test_results` = 0 rows) despite 368 logged model executions in `wh_model_runs`.