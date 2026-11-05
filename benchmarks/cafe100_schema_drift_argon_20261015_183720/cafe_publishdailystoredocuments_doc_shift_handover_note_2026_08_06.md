# Shift Handover Note — 2026-08-06 15:30:00

Business date `2026-08-06` handover across 2 registers (6-day operational window `2026-08-01` to `2026-08-06`: 1,358 total `receipts`, $16,970.66 gross revenue, 12 `register_sessions`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` row tracking a drawer from `opened_at` (`05:30:00`) to `closed_at` (`14:00:00`). |
| Cash Reconciliation | Comparison of physical `cash_drawer_counts` against system expected cash in `register_reconciliations`. |
| ZREL Receipt | Released, finalized customer transaction counted toward daily net and total sales. |
| ZVOID Receipt | Cancelled receipt recorded in `receipt_voids` (24 cumulative rows; 7 on `2026-08-06`). |

## 2. Metrics & Formulas

- **Over/Short (`over_short`)** = `cash_counted` − `cash_expected` per `register_id` and `business_date`.
- **Daily Gross Sales (`zrel_total_amount`)** = `zrel_net_sales` ($2,583.62) + `zrel_tax_amount` ($219.73) = $2,803.35 across 202 `zrel_receipt_count` tickets on `2026-08-06`.
- **Store Net Cash Variance** = SUM(`over_short`) across active registers (`1.50` + `-2.00` = `-0.50` for `2026-08-06`).

## 3. Register Reconciliations (2026-08-06)

| `register_id` | `opened_by_employee_id` |Shift Window | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- |
| `1` | `6` | `05:30:00` – `14:00:00` | $271.88 | $273.38 | $1.50 |
| `2` | `13` | `05:30:00` – `14:00:00` | $216.53 | $214.53 | -$2.00 |

## 4. Receipt Status Encodings

| Stored Code | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `ZREL` | Released sales receipt (`zrel_receipt_count` = 202 on `2026-08-06`). | Yes |
| `ZVOID` | Voided receipt (`zvoid_receipt_count` = 7, `void_count` = 7 on `2026-08-06`). | No |

## 5. Operational Caveats for Opening Crew

- **Maintenance & Calibrations**: 1 open row in `maintenance_work_orders` and 0 rows in `water_filter_changes`; `grinder_calibrations` (12 rows) must remain within the `26.0` to `30.0` operational window.
- **Inventory & Purchasing**: `stock_counts` has 0 rows (all 558 inventory changes are tracked via `stock_movements` and 24 in `waste_log`); no new purchase orders were issued after `2026-08-04` (6 `purchase_orders` vs. 12 `goods_receipts` and 12 `supplier_invoices` through `2026-08-06`).
- **Scheduling**: Opening templates in `shift_templates` start between `05:30` and `06:00`; verify coverage against the 1 active request in `time_off_requests` dated `2026-08-06`.
- **Refunds vs. Voids**: `refunds` (1 cumulative row, $3.00) are tracked separately from `receipt_voids` (24 rows) and are not subtracted from `zrel_receipt_count`.