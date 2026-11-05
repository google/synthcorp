# Finance Mart Memo: Gross-to-Net Bridge Void Handling

## 1. Terminology

| Term | Definition |
| --- | --- |
| Gross-to-Net Bridge | Accounting bridge reconciling gross sales to net sales via line deductions (voids, discounts, refunds). |
| `fin_mart_daily_sales` | Financial sales mart maintaining reconciliation integrity where void handling is `included in gross_sales`. |
| `ops_mart_store_scorecard` | Operational scorecard mart where void handling is `excluded` to track true physical throughput. |
| Voided Receipt | A transaction cancelled at the register, tracked in `receipt_voids` (181 rows). |

## 2. Metric Formulas

- **Finance Gross Sales** = SUM(`receipts.total_amount`) across all 9,158 receipts ($93,594.10), retaining voided tickets to form the base for gross-to-net reconciliation.
- **Finance Net Sales** = `gross_sales` − `void_amount` − `discount_amount` − `refund_amount`, reading void lines from `receipt_voids` (181 rows) and refunds from `refunds` (24 rows, $104.00).
- **Ops Gross Sales** = SUM(`receipts.total_amount`) WHERE receipt ID NOT IN (SELECT `receipt_id` FROM `receipt_voids`), removing cancelled register activity entirely.

## 3. Void Handling Encodings

| Target Table | Void Handling Setting | Behavior | Included in Gross Sales |
| --- | --- | --- | --- |
| `fin_mart_daily_sales` | `included in gross_sales` | Retains voided lines; deducts via bridge | Yes |
| `ops_mart_store_scorecard` | `excluded` | Filters out voided lines prior to aggregation | No |

## 4. Reporting Caveats

- Queries comparing gross revenue between `fin_mart_daily_sales` and `ops_mart_store_scorecard` will not match; the variance represents total voided ticket value across 181 `receipt_voids`.
- `refunds` (24 records totaling $104.00) occur post-settlement and must never be treated as voids in either mart.
- Both `fin_mart_daily_sales` and `ops_mart_store_scorecard` show 0 materialised rows pending pipeline execution as of 2026-08-12 16:00:00.