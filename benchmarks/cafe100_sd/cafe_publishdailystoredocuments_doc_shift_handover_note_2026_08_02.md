# Shift Handover Note — 2026-08-02 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Session | One `register_sessions` row per active terminal (`registers`: 2 rows; 4 sessions across `2026-08-01` to `2026-08-02`). |
| Cash Reconciliation | Pairing of `cash_drawer_counts` (4 rows) and `register_reconciliations` (4 rows) at session close (`14:00:00`). |
| Released Receipt | Finalized sale in `receipts` counted in `zrel_receipt_count` (213 for `2026-08-02`). |
| Voided Receipt | Cancelled ticket in `receipts` (`zvoid_receipt_count`: 4 on `2026-08-02`) backed by `receipt_voids` (11 total rows). |

## 2. Register Reconciliations (`business_date = '2026-08-02'`)

| `register_id` | `opened_by_employee_id` | `opened_at` | `closed_at` | `cash_expected` | `cash_counted` | `over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 6 | `2026-08-02 05:30:00` | `2026-08-02 14:00:00` | $306.34 | $305.34 | -$1.00 |
| 2 | 13 | `2026-08-02 05:30:00` | `2026-08-02 14:00:00` | $98.18 | $95.18 | -$3.00 |

## 3. Metrics & Formulas

- **Over/Short (`over_short`)** = `cash_counted` − `cash_expected`. For `2026-08-02`, combined variance across both registers is -$4.00 ($400.52 counted vs. $404.52 expected).
- **Daily Released Gross (`zrel_total_amount`)** = `zrel_net_sales` ($2,666.98) + `zrel_tax_amount` ($226.73) = $2,893.71 across 213 `zrel_receipt_count` tickets on `2026-08-02`.
- **Cumulative Receipt Gross** = $5,792.08 across 464 `receipts` (average $12.48), composed of 936 `receipt_lines` ($4,028.75) and 700 `receipt_line_modifiers` ($424.05).

## 4. Transaction Encodings (`2026-08-02`)

| Metric / Code | Stored Value (`2026-08-02`) | Meaning | Counts toward Net Sales |
| --- | --- | --- | --- |
| `zrel_receipt_count` | 213 | Released, settled customer receipts. | Yes (`zrel_net_sales` = $2,666.98) |
| `zvoid_receipt_count` | 4 | Voided receipts (`void_count` = 4; `v_void_count_view_2026_08_02`). | No |
| `refunds` | 0 rows | Customer refunds (0 rows across entire database). | No |

## 5. Operational Handover & Caveats

- **Opening Crew Schedule**: Templates in `shift_templates` (6 rows) start at `05:30` and `06:00`. Verify `grinder_calibrations` (4 rows, range `27.5` to `30.0`), `temperature_readings` (16 rows), and `sanitation_checks` (4 rows).
- **Roasting & Inventory**: 1 `roast_batches` row and 1 `cupping_sessions` row completed on `2026-08-02` from `green_coffee_lots` (4 rows, received `2026-07-25`). `stock_counts` has 0 rows; variances rely on `stock_movements` (187 rows) and `waste_log` (9 rows).
- **Payment Settlement Lag**: 436 `receipt_payments` total $6,153.29 (plus 83 `gift_card_transactions` totaling $2,438.33), while `bank_transactions` (2 rows, $4,904.18) extend into `2026-08-03`.
- **Unrun Tables**: `maintenance_work_orders`, `water_filter_changes`, `catering_orders`, and `weekly_store_sales_summary` contain 0 rows.