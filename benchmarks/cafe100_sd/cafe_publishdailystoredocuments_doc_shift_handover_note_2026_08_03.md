# Shift Handover Note — 2026-08-03 15:30:00

Business date `2026-08-03`, registers `1` and `2` closed at `2026-08-03 14:00:00`. Three-day operational window (`2026-08-01` to `2026-08-03`): 693 `receipts` ($8,675.24 gross, $12.52 avg), 6 `register_sessions`, 6 `register_reconciliations`, 13 `receipt_voids`, 0 `refunds`.

## 1. Terminology & Register Sessions (2026-08-03)

| Term / Register | Definition / Session Figures |
| --- | --- |
| `business_date` | Accounting date (`2026-08-03`) tying `register_sessions`, `cash_drawer_counts`, and `register_reconciliations`. |
| Register `1` | Opened `05:30:00` (`opened_by_employee_id = 6`), closed `14:00:00`. `cash_expected`: $292.53, `cash_counted`: $293.03, `over_short`: +$0.50. |
| Register `2` | Opened `05:30:00` (`opened_by_employee_id = 13`), closed `14:00:00`. `cash_expected`: $250.05, `cash_counted`: $252.05, `over_short`: +$2.00. |
| Catering Order | 1 order logged on `2026-08-03` (`catering_orders` = $161.25 across 3 `catering_order_items` totaling $10.75 unit base). |

## 2. Metrics & Formulas

- **Drawer Over/Short** = `cash_counted - cash_expected` in `register_reconciliations`. For `2026-08-03`, total expected cash across both drawers was $542.58, counted was $545.08, yielding a combined `over_short` of +$2.50.
- **Daily Released Gross (`zrel_total_amount`)** = `zrel_net_sales + zrel_tax_amount`. On `2026-08-03`: $2,874.66 + $244.51 = $3,119.17 across `zrel_receipt_count = 221`.
- **Tip Pool Allocation Variance** = `SUM(tip_allocations) - SUM(tip_pools)`. Across the 3-day window (3 `tip_pools`, 13 `tip_allocations`), $1,184.14 allocated vs. $1,184.13 pooled (+$0.01 rounding delta).

## 3. Receipt Status Encodings (2026-08-03 Flow)

| Stored Prefix / Metric | Meaning | Counts toward net sales |
| --- | --- | --- |
| `zrel` (`zrel_receipt_count`: 221) | Released and settled POS receipts ($2,874.66 net, $244.51 tax, $3,119.17 total). | Yes |
| `zvoid` (`zvoid_receipt_count`: 2) | Voided receipts matching `void_count = 2` on `2026-08-03` (13 `receipt_voids` across `2026-08-01`..`2026-08-03`). | No |

## 4. Reporting Caveats & Opening Crew Handover

- `receipt_payments` totals $9,272.46 across 655 records (`2026-08-01`..`2026-08-03`), exceeding `receipts` gross ($8,675.24 across 693 records) because split tenders, tips, and 98 `gift_card_transactions` ($2,794.06) post separately.
- `bank_transactions` (3 rows, $7,276.37) span `2026-08-02` to `2026-08-04` due to next-day deposit clearing; do not join strictly on `business_date` without a +1 day lag.
- Opening crew (`shift_templates` start `05:30` and `06:00`): verify `grinder_calibrations` remain within the `26.0` to `30.0` range (6 calibrations logged) and log `sanitation_checks` (6 logged) and `temperature_readings` (24 logged).
- Zero `stock_counts`, `water_filter_changes`, or `maintenance_work_orders` are open; 13 `waste_log` rows and 280 `stock_movements` are recorded to date.