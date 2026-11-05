# Customer Complaint Resolution Note — Window 2026-08-13 13:00:00

Operational state through 2026-08-13: 2,959 `receipts` ($37,102.78 gross, $12.54 average), 5 `incident_reports`, and 3 `refunds` ($16.00 total, $5.33 average).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Incident Report | Row in `incident_reports` (5 total) logging operational events, customer complaints, and resolutions. |
| Customer Recovery Refund | Row in `refunds` (3 total) compensating a guest; linked to the original transaction via `receipt_id`. |
| Released Receipt | Row in `receipts` with `status_code = 'ZREL'`; immutable after settlement even if partially refunded later. |

## 2. Incident & Refund Record (2026-08-13)

| Field | Stored Value |
| --- | --- |
| `incident_id` / `incident_ts` | `5` / `2026-08-13 13:16:54` |
| `incident_type` | `customer_complaint` |
| `description` | Guest reported espresso drink tasted overly bitter and pastry item was missing. |
| `resolution` | Reviewed ticket with barista on duty, remade beverage, and issued customer recovery refund. |
| `receipt_id` / `receipt_business_date` | `2641` / `2026-08-12` |
| `receipt_status_code` / `original_receipt_total` | `ZREL` / `26.04` |
| `refund_id` / `refund_ts` | `3` / `2026-08-13 13:47:23` |
| `refund_amount` / `refund_reason` | `4.0` / `customer_complaint` |

## 3. Metrics & Formulas

- **Net Receipt Value** = `receipts.total_amount` − COALESCE(SUM(`refunds.refund_amount`), 0) joined on `receipt_id`. For `receipt_id = 2641`, net value is `26.04 - 4.0 = 22.04`.
- **Store Net Sales** = SUM(`receipts.total_amount` WHERE `status_code = 'ZREL'`) − SUM(`refunds.refund_amount`). Across all records: `$37,102.78` gross receipts less `$16.00` total refunds.

## 4. Status & Category Encodings

| Table.Column | Stored Value | Meaning | Counts in Gross Receipts |
| --- | --- | --- | --- |
| `receipts.status_code` | `ZREL` | Released, finalized POS receipt (retained after refund). | Yes |
| `incident_reports.incident_type` | `customer_complaint` | Guest service or product quality escalation. | N/A |
| `refunds.refund_reason` | `customer_complaint` | Monetary recovery tied to a service complaint. | Deducted for Net |

## 5. Reporting Caveats

- Issuing a refund (`refund_id = 3`) does not mutate `receipts.status_code` or `receipts.total_amount`; `receipt_id = 2641` permanently retains `status_code = 'ZREL'` and `26.04`.
- Cross-day timing: `receipt_id = 2641` has `receipt_business_date = '2026-08-12'`, whereas `incident_id = 5` (`13:16:54`) and `refund_id = 3` (`13:47:23`) occurred on `2026-08-13`.
- Resolution views are published per event date: `view_complaint_resolution_2026_08_04` (1 row, $5.43), `view_complaint_resolution_2026_08_09` (1 row), and `view_complaint_resolution_2026_08_13` (1 row).