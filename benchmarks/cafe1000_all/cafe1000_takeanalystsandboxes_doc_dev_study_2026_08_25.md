# Developer Sandbox Sampling and Modeling (sbx_dev) Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| `sbx_dev_receipts_sample` | 8-row sample isolated for rapid receipt test validation. |
| `sbx_dev_receipt_lines_sample` | 8-row sample table holding $9,104.81 in test line items ($1,138.10 average). |
| `sbx_dev_dim_store_test` | Staging store dimension containing 21 test store records. |
| `sbx_dev_fct_receipts_test` | Unit test fact table containing 8 validation receipts from 2026-08-08. |

## 2. Bespoke Metrics & Thresholds

- **Sample Line Revenue**: SUM(`gross_amount`) across `sbx_dev_receipt_lines_sample`; fixed at $9,104.81 for the 8 test lines.
- **Store Staging Coverage**: COUNT(`store_id`) in `sbx_dev_dim_store_test` ÷ COUNT(`store_id`) in `dim_store`; baseline ratio is 21 ÷ 27 (77.8%).
- **Fact Parity Ratio**: COUNT(*) from `sbx_dev_fct_receipts_test` ÷ COUNT(*) from `sbx_dev_receipts_sample`; must equal 1.0 (8 ÷ 8 records).

## 3. Environment Status Encodings

| Stored value | Meaning | Counts toward testing |
| --- | --- | --- |
| `sbx_dev` | Developer sandbox tables (`sbx_dev_*`, 4 active tables). | Yes |
| `wh_backfill_queue` | Queued test execution runs (126 records). | Pending |
| `wh_backfill_errors` | Test execution run failures (6 records). | No |

## 4. Reporting Caveats

- `sbx_dev_receipt_lines_sample` contains 8 rows totaling $9,104.81; do not extrapolate to production `receipt_lines` (71,545 rows, $341,173.40).
- `sbx_dev_dim_store_test` includes 21 stores, omitting 5 stores present in `stores` (26 rows) and 6 stores present in `dim_store` (27 rows).
- All `sbx_dev` sample receipt records are restricted exclusively to transaction date 2026-08-08.
- Warehouse testing references 2,951 results in `wh_test_results` across 227 models in `wh_model_registry`.