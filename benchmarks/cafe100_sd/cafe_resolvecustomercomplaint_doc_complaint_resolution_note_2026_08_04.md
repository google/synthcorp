# Customer Complaint Resolution Note — Window Starting 2026-08-04 13:00:00

Operational state as of `2026-08-04 13:00:00`: 935 `receipts` ($11,652.75 gross, $12.46 avg across `2026-08-01` to `2026-08-04`), 16 `receipt_voids`, 1 `refunds` row ($3.00), and 1 `incident_reports` row consolidated in `view_complaint_resolution_2026_08_04` (1 row).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Incident Report | One `incident_reports` row documenting an operational issue (`incident_id = 1`, logged at `incident_ts = '2026-08-04 13:22:37'`). |
| Customer Recovery Refund | A partial or full monetary return posted to `refunds` (`refund_id = 1`, `refund_ts = '2026-08-04 13:00:28'`, `refund_amount = 3.0`). |
| Linked Receipt | The original POS transaction in `receipts` (`receipt_id = 411`, `receipt_business_date = '2026-08-02'`, `original_receipt_total = 5.43`). |

## 2. Metrics & Resolution Formulas

- **Net Adjusted Receipt Value** = `original_receipt_total` (`receipts`) − `refund_amount` (`refunds`). For `receipt_id = 411`, $5.43 − $3.00 = $2.43.
- **Store Net Revenue** = Gross `receipts` ($11,652.75 across 935 rows) − `refunds` ($3.00 across 1 row) = $11,649.75.
- **Incident Refund Recovery Rate** = `refund_amount` ÷ `original_receipt_total`. For `incident_id = 1`, $3.00 ÷ $5.43 = 55.25%.

## 3. Status & Category Encodings

| Stored value | Table / Column | Meaning | Counts toward gross revenue |
| --- | --- | --- | --- |
| `ZREL` | `receipts.status_code` | Released/settled POS receipt (`receipt_id = 411`). | Yes (retains `ZREL` after refund) |
| `customer_complaint` | `incident_reports.incident_type` | Guest reported overly bitter espresso and missing pastry. | N/A |
| `customer_complaint` | `refunds.refund_reason` | Remade beverage and issued $3.00 recovery refund. | No (deducted for net revenue) |

## 4. Reporting Caveats

- Issuing a refund creates a standalone row in `refunds` (`refund_id = 1`) and does not mutate the original receipt's `status_code` in `receipts` (`receipt_id = 411` remains `'ZREL'`).
- Cross-day settlement lag: `refund_id = 1` occurred on `2026-08-04 13:00:28` against `receipt_id = 411` from `receipt_business_date = '2026-08-02'`.
- Within the `2026-08-04 13:00:00` window, `refund_ts` (`13:00:28`) precedes `incident_ts` (`13:22:37`) because POS recovery is processed at the register before back-office incident logging.
- Pre-aggregated tables (`daily_sales_summary`, `register_reconciliations`) only cover `2026-08-01` through `2026-08-03` and exclude the `2026-08-04` refund.