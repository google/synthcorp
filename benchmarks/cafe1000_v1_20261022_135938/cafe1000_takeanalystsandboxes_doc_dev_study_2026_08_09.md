# Analyst Reference Note: `sbx_dev` Sampling & Staging Validation

Simulation state as of 2026-08-09 14:00:00 across core tables, intermediate pipelines, and developer sandbox models.

## 1. Business Terminology

| Term | Definition |
| --- | --- |
| `sbx_dev` family | Developer sandbox tables used for testing downstream transformations and mart models without mutating base tables. |
| Production base receipt | Row in `receipts` (6,854 rows, $66,583.33 gross) or `receipt_lines` (15,682 rows, $68,590.50 gross). |
| Staged POS ticket | Standardized POS extract in `stg_pos_tickets` (708 rows) and `stg_pos_ticket_items` (1,857 rows). |
| Dimension staging | Pipeline test fixtures populating 21 store rows in `sbx_dev_dim_store_test` against 20 physical `stores`. |

## 2. Bespoke Formulas & Testing Thresholds

- **Sample Line Gross Total**: SUM(`gross_amount`) from `sbx_dev_receipt_lines_sample` = exactly $9,104.81 across 8 sampled records (avg $1,138.10).
- **Receipt Sample Line Rate**: COUNT(`sbx_dev_receipt_lines_sample`) ÷ COUNT(`sbx_dev_receipts_sample`) = 1.00 (8 lines / 8 receipts).
- **Store Staging Variance Delta**: COUNT(*) in `sbx_dev_dim_store_test` (21 rows) − COUNT(*) in `stores` (20 rows) = +1 record (accounts for test/dummy location).
- **Test Fact Reconciliation Rate**: COUNT(*) in `sbx_dev_fct_receipts_test` (8 rows) ÷ COUNT(*) in `sbx_dev_receipts_sample` (8 rows) = 1.0 (100% test fixture load).

## 3. Sandbox Status & Fixture Encodings

| Stored value | Meaning | Counts in production marts |
| --- | --- | --- |
| `sbx_dev_receipts_sample` | 8 sampled receipts partitioned on 2026-08-08 | No |
| `sbx_dev_receipt_lines_sample` | 8 sampled receipt line items ($9,104.81 total) | No |
| `sbx_dev_fct_receipts_test` | Fact load validation table (8 rows) on 2026-08-08 | No |
| `sbx_dev_dim_store_test` | Store dimension test stage (21 rows, America/Los_Angeles) | No |

## 4. Reporting Caveats

- `sbx_dev_receipts_sample`, `sbx_dev_receipt_lines_sample`, and `sbx_dev_fct_receipts_test` evaluate exclusively on window `2026-08-08`. Do not join to multi-day time ranges.
- Production dimension `stores` contains 20 rows, whereas `sbx_dev_dim_store_test` and `dim_store` contain 21 rows; queries verifying store dimension constraints must accommodate the staging record.
- Unrelated developer sandboxes (`sbx_tom_*`, `sbx_ana_*`, `sbx_lena_*`) currently contain 0 rows and must not be queried.
- Sample gross amounts in `sbx_dev_receipt_lines_sample` reflect aggregated test bundles ($1,138.10 ticket avg) and diverge from base `receipt_lines` average ($4.37).