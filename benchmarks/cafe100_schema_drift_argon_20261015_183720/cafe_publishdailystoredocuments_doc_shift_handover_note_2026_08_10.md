# Shift Handover Note — 2026-08-10 15:30:00

Store operations from 2026-08-01 to 2026-08-10: 2 `registers`, 20 `register_sessions`, 2,288 `receipts` ($28,790.46 gross revenue, $12.58 average ticket), and 43 `receipt_voids`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Business Date | `business_date` on `register_sessions` and `daily_sales_summary` (active window 2026-08-01 to 2026-08-10). |
| Register Session | One row in `register_sessions` tied to `register_id` (1 or 2), `opened_by_employee_id`, `opened_at`, and `closed_at`. |
| Drawer Reconciliation | Matching `cash_drawer_counts` (20 rows) against `register_reconciliations` (20 rows) at session close. |
| Tip Pool | Daily pooled gratuities in `tip_pools` (10 rows, $3,861.78 total) distributed across `tip_allocations` (40 rows, $3,861.75 total). |

## 2. Metrics & Reconciliations (2026-08-10)

- **Drawer Over/Short** = `cash_counted` − `cash_expected`.
- **Register 1 (`register_id = 1`)**: Opened 2026-08-10 05:30:00 by `opened_by_employee_id = 13`, closed 14:00:00. `cash_expected` = $355.04, `cash_counted` = $355.54, `over_short` = $0.50.
- **Register 2 (`register_id = 2`)**: Opened 2026-08-10 05:30:00 by `opened_by_employee_id = 6`, closed 14:00:00. `cash_expected` = $144.48, `cash_counted` = $142.98, `over_short` = -$1.50.
- **Daily Gross Receipts (`zrel_total_amount`)** = `zrel_net_sales` + `zrel_tax_amount`. On 2026-08-10, 222 `zrel_receipt_count` generated $2,812.23 `zrel_net_sales` + $239.13 `zrel_tax_amount` = $3,051.36 `zrel_total_amount`.
- **Void Alignment**: On 2026-08-10, `zvoid_receipt_count` = 5 and `void_count` = 5.

## 3. Receipt Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released, settled receipt (`zrel_receipt_count` = 222 on 2026-08-10). | Yes |
| `ZVOID` | Voided receipt (`zvoid_receipt_count` = 5 on 2026-08-10; 43 total in `receipt_voids`). | No |

## 4. Next-Day Opening Crew Handover & Caveats

- **Opening Shift Templates**: `shift_templates` start at 05:30 and 06:00. Both registers must open by 05:30:00.
- **Equipment & Calibration**: Verify `grinder_calibrations` remain within the 26.0 to 30.0 range (22 logged calibrations across 15 `equipment` rows). Follow up on 1 `health_inspections` record from 2026-08-10 (3 `inspection_findings`) and 3 open `maintenance_work_orders`.
- **View Naming Change**: Daily diagnostic views switched prefixes on 2026-08-08 from `v_void_count_view_YYYY_MM_DD` (used 2026-08-01..07) to `view_zvoid_count_YYYY_MM_DD` (used 2026-08-08..10).
- **Payment vs. Receipt Totals**: `receipt_payments` (2,178 rows, $30,667.29) exceeds `receipts` ($28,790.46) due to tips and `gift_card_transactions` (199 rows, $4,631.31).