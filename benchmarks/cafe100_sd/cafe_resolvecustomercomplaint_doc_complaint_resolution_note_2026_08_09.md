# Customer Complaint Resolution Note — Window 2026-08-09 13:00:00

Store state through `2026-08-09 13:00:00` (operational window `2026-08-01` to `2026-08-09`): 2,056 `receipts` ($25,914.38 gross revenue, $12.60 average ticket), 3 `incident_reports`, and 2 `refunds` ($12.00 total, $6.00 average).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Incident Report | One `incident_reports` row logging operational or guest issues (3 rows total). |
| Goodwill Refund | A `refunds` row where `refund_amount` may exceed the linked receipt's `original_receipt_total`. |
| Linked Receipt | The original `receipts` record referenced by `receipt_id` in `incident_reports` and `refunds`. |
| Resolution View | Daily analytical view (`view_complaint_resolution_2026_08_09`, 1 row) joining incident, receipt, and refund records. |

## 2. Incident & Refund Record (2026-08-09 Window)

| Field | Stored Value |
| --- | --- |
| `incident_id` / `incident_ts` | `3` / `2026-08-09 13:33:16` |
| `incident_type` | `customer_complaint` |
| `description` | Guest reported order preparation error and extended wait at counter pickup. |
| `resolution` | Apologized to guest, logged quality feedback with shift lead, and issued partial goodwill refund. |
| `receipt_id` / `receipt_business_date` | `1628` / `2026-08-08` |
| `receipt_status_code` / `original_receipt_total` | `ZREL` / `$7.05` |
| `refund_id` / `refund_ts` | `2` / `2026-08-09 13:28:11` |
| `refund_amount` / `refund_reason` | `$9.00` (`9.0`) / `customer_complaint` |

## 3. Metrics & Formulas

- **Gross Receipt Revenue** = `SUM(receipts.total_amount)` WHERE `status_code = 'ZREL'` ($25,914.38 across 2,056 receipts).
- **Total Refund Outflow** = `SUM(refunds.refund_amount)` ($12.00 across 2 rows; `refund_id = 2` accounts for $9.00, prior `2026-08-04` resolution view logged $5.43 original receipt total).
- **Net Complaint Impact** = `refunds.refund_amount - original_receipt_total` ($9.00 − $7.05 = $1.95 net goodwill overage on `receipt_id = 1628`).

## 4. Status & Category Encodings

| Stored Value | Table / Column | Meaning | Counts Toward Gross Receipts |
| --- | --- | --- | --- |
| `ZREL` | `receipts.status_code` | Released, finalized POS receipt (retained even after refund). | Yes |
| `customer_complaint` | `incident_reports.incident_type` | Guest-initiated service or quality escalation. | N/A |
| `customer_complaint` | `refunds.refund_reason` | Refund issued to resolve a guest complaint. | No (tracked in `refunds`) |

## 5. Reporting Caveats

- Issuing a refund does not mutate `receipts.status_code`; `receipt_id = 1628` remains `ZREL` and stays in gross receipt aggregations.
- Refunds are tracked exclusively as separate rows in `refunds` (2 rows) and never in `receipt_voids` (38 rows).
- Cross-day lag: `receipt_id = 1628` has `receipt_business_date = '2026-08-08'`, whereas `refund_id = 2` (`13:28:11`) and `incident_id = 3` (`13:33:16`) posted on `2026-08-09`.
- `refund_ts` (`13:28:11`) precedes `incident_ts` (`13:33:16`) by 5 minutes and 5 seconds because POS refund processing occurs prior to shift-lead log entry.