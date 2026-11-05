# Shift Handover Note — 2026-08-07 15:30:00

Document type: `shift handover note`. Covers operational window 2026-08-01 to 2026-08-07 across 2 registers (14 total rows in `register_sessions`, `cash_drawer_counts`, and `register_reconciliations`; 1,596 total rows in `receipts` totaling $19,975.39).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One row in `register_sessions` bounded by `opened_at` and `closed_at` for a given `business_date` and `register_id`. |
| Drawer Reconciliation | Pairing of `cash_drawer_counts` (`cash_counted`) and `register_reconciliations` (`cash_expected`, `over_short`) at session close. |
| Released Receipt | Finalized sale in `receipts` counted in `zrel_receipt_count` and `daily_sales_summary`. |
| Voided Receipt | Cancelled transaction recorded in `receipt_voids` (29 cumulative rows; 5 on 2026-08-07). |

## 2. Metrics & Reconciliations (2026-08-07)

- **Cash Over/Short** = `cash_counted` − `cash_expected`. Net store variance on 2026-08-07 is +$1.00 across both registers:
  - `register_id = 1` (opened by `opened_by_employee_id = 13`, 05:30:00–14:00:00): `cash_expected` $177.54, `cash_counted` $177.04, `over_short` -$0.50.
  - `register_id = 2` (opened by `opened_by_employee_id = 6`, 05:30:00–14:00:00): `cash_expected` $341.51, `cash_counted` $343.01, `over_short` +$1.50.
- **Daily Gross Total** = `zrel_net_sales` ($2,945.46) + `zrel_tax_amount` ($250.44) = `zrel_total_amount` ($3,195.90) across `zrel_receipt_count = 227` released receipts.
- **Line & Payment Volume** = 3,240 `receipt_lines` ($13,807.00), 2,384 `receipt_line_modifiers` ($1,445.25), and 1,522 `receipt_payments` ($21,306.14) from 2026-08-01 to 2026-08-07.

## 3. Transaction Encodings (2026-08-07)

| Metric / Code | Meaning | 2026-08-07 Value | Counts toward `zrel_net_sales` |
| --- | --- | --- | --- |
| `zrel` (`zrel_receipt_count`) | Released POS receipts | 227 | Yes ($2,945.46 net / $3,195.90 total) |
| `zvoid` (`zvoid_receipt_count`) | Voided POS receipts (`void_count = 5`) | 5 | No |
| `refunds` | Post-settlement reversals (1 cumulative row) | $3.00 (2026-08-01..07) | No |

## 4. Opening Crew Handover & Caveats

- **Opening Schedule & Calibration**: Morning `shift_templates` start at 05:30 and 06:00. Openers must log `grinder_calibrations` (14 rows logged, range 26.0 to 30.0) and `sanitation_checks` (14 rows).
- **Pending Maintenance & Inventory**: 1 row in `maintenance_work_orders` and 2 rows in `incident_reports` are active. `water_filter_changes` and `stock_counts` have 0 rows; use `stock_movements` (653 rows) and `waste_log` (30 rows) for stock checks.
- **Settlement Timing**: `bank_transactions` (7 rows, $16,786.57) post through 2026-08-08, lagging `card_settlements` (7 rows, $448.10, 2026-08-01 to 2026-08-07) by one day.