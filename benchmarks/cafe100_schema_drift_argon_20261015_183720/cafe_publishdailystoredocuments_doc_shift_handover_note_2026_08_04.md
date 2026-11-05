# Shift Handover Note — 2026-08-04 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One row in `register_sessions` (8 total across 2026-08-01 to 2026-08-04 for 2 `registers`). |
| Reconciliation | Joins `cash_drawer_counts` (8 rows) and `register_reconciliations` (8 rows) per session close. |
| ZREL Receipt | Completed and settled receipt in `receipts` (231 on 2026-08-04; 935 total across 2026-08-01 to 2026-08-04). |
| ZVOID Receipt | Cancelled receipt logged in `receipt_voids` (3 on 2026-08-04; 16 total). |

## 2. Metrics & Reconciliations (2026-08-04)

- **Over/Short (`over_short`)** = `cash_counted` − `cash_expected`. Net variance across both registers on 2026-08-04 is +$1.00.
- **ZREL Gross Total (`zrel_total_amount`)** = `zrel_net_sales` ($2,943.51) + `zrel_tax_amount` ($250.28) = $3,193.79 across 231 receipts on 2026-08-04.
- **4-Day Receipt Gross (`receipts`)** = $11,652.75 across 935 receipts ($12.46 average ticket); `receipt_lines` (1,875 rows) sum to $8,028.75 ($4.28 average) plus `receipt_line_modifiers` (1,382 rows, $835.85).

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 13 | 2026-08-04 05:30:00 | 2026-08-04 14:00:00 | $278.79 | $280.29 | $1.50 |
| 2 | 6 | 2026-08-04 05:30:00 | 2026-08-04 14:00:00 | $203.16 | $202.66 | -$0.50 |

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released, settled transaction (231 on 2026-08-04). | Yes |
| `ZVOID` | Voided receipt (3 on 2026-08-04 (`zvoid_receipt_count` = 3, `void_count` = 3); 16 total in `receipt_voids`). | No |

## 4. Reporting Caveats & Opening Handover

- `receipt_payments` (890 rows, $12,466.25 gross, $14.01 average) exceeds `receipts` gross ($11,652.75) because gift card loads (`gift_card_transactions`: 112 rows, $3,038.64) and tips (`tip_pools`: 4 rows, $1,583.65; `tip_allocations`: 18 rows, $1,583.64) settle through payment rows.
- `refunds` (1 row, $3.00) and `waste_log` (16 rows) are tracked in dedicated tables and are not deducted from `zrel_net_sales`.
- Opening crew (`shift_templates` starting 05:30 to 06:00) must verify `grinder_calibrations` (8 rows, range 26.0 to 30.0); `stock_counts`, `maintenance_work_orders`, and `water_filter_changes` have 0 rows logged.
- Review 1 open record in `incident_reports` and 1 row in `view_complaint_resolution_2026_08_04` at shift start.