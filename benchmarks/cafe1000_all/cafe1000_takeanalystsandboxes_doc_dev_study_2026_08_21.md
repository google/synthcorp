# Developer Sandbox Sampling and Modeling (sbx_dev)

## Terminology

| Term | Definition |
| --- | --- |
| `sbx_dev_receipt_lines_sample` | 8-row developer sample table capturing receipt lines on 2026-08-08. |
| `sbx_dev_dim_store_test` | Staging test dimension containing 21 store rows for model verification. |
| `sbx_dev_fct_receipts_test` | Fact test validation dataset containing 8 receipt rows on 2026-08-08. |
| `wh_test_results` | Data warehouse test log tracking 2,043 test executions across models. |

## Metrics and Formulas

- **Sample Line Average** = `Gross Revenue` ÷ `Volume` across `sbx_dev_receipt_lines_sample`: $9,104.81 ÷ 8 = $1,138.10.
- **Store Staging Deficit** = COUNT(`dim_store.store_id`) − COUNT(`sbx_dev_dim_store_test.store_id`): 27 − 21 = 6 missing store dimensions.
- **Fact Validation Pass Ratio** = COUNT(`sbx_dev_fct_receipts_test.receipt_id`) ÷ COUNT(`sbx_dev_receipts_sample.receipt_id`): exactly 8 ÷ 8 = 1.0 (100%).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Zero-spend or released loyalty member partition tracked in daily telemetry views. | No |
| `ACTIVE` | Valid operating retail store entity in `dim_store` (27 total rows). | Yes |

## Reporting Caveats

- `sbx_dev_receipt_lines_sample` records an average line amount of $1,138.10 ($9,104.81 gross across 8 rows), whereas production `receipt_lines` averages $4.52 ($183,326.85 gross across 40,515 rows).
- All `sbx_dev` receipt fixtures (`sbx_dev_receipts_sample`, `sbx_dev_receipt_lines_sample`, `sbx_dev_fct_receipts_test`) are strictly bounded to single date `2026-08-08`.
- `sbx_dev_dim_store_test` holds 21 rows, underrepresenting production `stores` (26 rows) and transformed `dim_store` (27 rows).
- Production `fct_receipts` spans 20260801 to 20260820 with 16,752 records ($183,348.64 gross); sandbox runs do not reflect this full date range.