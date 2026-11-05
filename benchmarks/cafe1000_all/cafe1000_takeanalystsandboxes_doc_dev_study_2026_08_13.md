# sbx_dev Sampling and Fact Validation Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| `sbx_dev_receipts_sample` | Staged developer sample table holding 8 receipt header test records from 2026-08-08. |
| `sbx_dev_receipt_lines_sample` | Line-level developer sample containing 8 records with $9,104.81 gross test volume. |
| `sbx_dev_dim_store_test` | Store dimension test table containing 21 staging records, aligned to `dim_store`. |
| `sbx_dev_fct_receipts_test` | Fact table validation model containing 8 test receipts evaluated on 2026-08-08. |

## 2. Bespoke Metrics and Thresholds

- **Sample Line Revenue** = SUM(`gross_amount`) from `sbx_dev_receipt_lines_sample`; totals $9,104.81 across 8 rows.
- **Sample Average Ticket** = SUM(`gross_amount`) / COUNT(`receipt_line_id`) in `sbx_dev_receipt_lines_sample`; evaluates to $1,138.10.
- **Store Dimension Coverage** = COUNT(`store_id`) in `sbx_dev_dim_store_test`; must equal 21 (matching `dim_store` 21 rows, compared to `stores` 20 rows).
- **Fact Test Row Parity** = COUNT(`receipt_id`) in `sbx_dev_fct_receipts_test` minus COUNT(`receipt_id`) in `sbx_dev_receipts_sample`; must evaluate to 0 (8 rows each).

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Active loyalty member state tracked in daily validation audit views (`view_member_zrel_count_2026_08_08` to `view_member_zrel_count_2026_08_13`). | Yes |
| `COMPLETED` | Fully tendered transactions captured in `pos_tenders` (8,185 rows; $91,981.04). | Yes |
| `VOID` | Cancelled line items or tickets flagged in `receipt_voids` (195 rows) and `pos_voids_raw` (169 rows). | No |

## 4. Reporting Caveats

- `sbx_dev_receipt_lines_sample` average ticket ($1,138.10) reflects test distributions and diverges heavily from production `receipt_lines` average ($4.46 across 23,531 rows).
- `sbx_dev_dim_store_test` contains 21 rows matching warehouse model `dim_store` (21 rows), exceeding production operational table `stores` (20 rows) by 1 entity.
- All transaction records in `sbx_dev_receipts_sample`, `sbx_dev_receipt_lines_sample`, and `sbx_dev_fct_receipts_test` are strictly restricted to operational date `2026-08-08`.
- Operational metrics reflect simulation cutoff timestamp 2026-08-13 14:00:00.