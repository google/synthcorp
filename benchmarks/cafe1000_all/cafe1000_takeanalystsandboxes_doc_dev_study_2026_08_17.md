# Developer Sandbox Sampling and Modeling Reference (sbx_dev)

## 1. Terminology

| Term | Definition |
| --- | --- |
| `sbx_dev_receipts_sample` | Staged POS sample table containing 8 test receipts for 2026-08-08. |
| `sbx_dev_receipt_lines_sample` | Staged receipt item sample with 8 rows totaling $9,104.81 in gross amount. |
| `sbx_dev_dim_store_test` | Store dimension test harness staged with 21 location records. |
| `sbx_dev_fct_receipts_test` | Fact test validation dataset containing 8 transformed receipts for 2026-08-08. |

## 2. Bespoke Metric Formulas

- **Sample Line Average Ticket** = SUM(`gross_amount`) ÷ COUNT(`receipt_line_id`) = $9,104.81 ÷ 8 = $1,138.10 (reads `sbx_dev_receipt_lines_sample.gross_amount`).
- **Store Dimension Test Coverage** = COUNT(`store_id`) in `sbx_dev_dim_store_test` ÷ COUNT(`store_id`) in `dim_store` = 21 ÷ 27 = 77.78%.
- **Fact Sample Parity** = COUNT(`receipt_id`) in `sbx_dev_fct_receipts_test` − COUNT(`receipt_id`) in `sbx_dev_receipts_sample` = 8 − 8 = 0.

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Released member state tracked in daily verification views (e.g. `view_member_zrel_count_2026_08_08`). | No |
| `void` | Transaction void logged in `receipt_voids` (255 rows in production). | No |
| `refund` | Returned transaction logged in `refunds` (32 rows, $168.00 total). | No |

## 4. Reporting Caveats

- Average ticket in `sbx_dev_receipt_lines_sample` ($1,138.10) reflects test distributions; production `receipt_lines` average $4.50 across 31,502 rows ($141,745.95 total).
- `sbx_dev_dim_store_test` covers 21 stores, omitting 5 of the 26 base `stores` and 6 of the 27 `dim_store` records.
- Sandbox sample tables (`sbx_dev_*`) restrict operational records strictly to date 2026-08-08, omitting production ranges (2026-08-01 through 2026-08-17).
- Do not mix sandbox test tables with core analytics marts (`fct_receipts` holds 6,378 rows; `fct_receipt_lines` holds 16,329 rows).