# Staff Meeting Minutes — Week Ending 2026-08-07 16:00:00

Window: `2026-08-01` to `2026-08-07`. Store logged 1,596 `receipts` ($19,975.39 gross; 1,523 net `receipt_count`), $19,636.40 `net_sales`, $1,669.74 `tax_collected`, and -$13,526.66 `total_variance_cost`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Settled Receipt | Included in `receipt_count` (1,523); reconciles against 1,522 `receipt_payments` ($21,306.14) and 1 `refunds` row ($3.00). |
| Dial-In Check | One `grinder_calibrations` row (14 logged, 2 per day across 15 `equipment` units). |
| Sanitation Sweep | One `sanitation_checks` row (14 logged) paired with 56 `temperature_readings`. |
| Opening Shift | `shift_templates` starting `05:30` to `06:00` across 54 `shift_assignments` and 54 `time_punches`. |

## 2. Metrics & Thresholds

- **Net Sales ($19,636.40)** = `receipt_lines` ($13,807.00 across 3,240 rows) + `receipt_line_modifiers` ($1,445.25 across 2,384 rows) + `online_orders` ($1,377.00 across 171 rows) + `catering_orders` ($761.25 across 2 rows) + `gift_card_transactions` adjustments, less 29 `receipt_voids` and 1 `refunds` ($3.00).
- **Total Variance Cost (-$13,526.66)** = SUM(variance cost) in `weekly_inventory_variance` (40 rows on `2026-08-07`, matching 40 `stock_counts`, 40 `ingredients`, and 30 `waste_log` rows).
- **Espresso Calibration Window** = `grinder_calibrations` extraction time must stay between `26.0` and `30.0` seconds.
- **AP Settlement** = 14 `ap_payments` ($7,552.78 on `2026-08-07`) matching 14 `supplier_invoices` ($7,552.78) and 14 `goods_receipts` (63 lines).

## 3. Operational & View Encodings

| Stored Identifier | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `v_member_zrel_count_view_2026_08_01`..`07` | Daily `ZREL` loyalty member activity views (7 views, 1 row each). | No |
| `v_void_count_view_2026_08_01`..`07` | Daily void tracking across 29 `receipt_voids`. | No |
| `v_free_drink_count_view_2026_08_01`..`07` | Daily comped drink tracking (22 `reward_redemptions`, 484 `promotion_redemptions`). | No |
| `v_gc_reload_count_view_2026_08_01`..`07` | Gift card reloads within 154 `gift_card_transactions` ($3,764.68). | No |
| `v_gc_spend_count_view_2026_08_01`..`07` | Gift card redemptions applied to `receipt_payments`. | Yes |
| `v_rem_pay_count_view_2026_08_01`..`07` | Remaining non-GC tender in `receipt_payments`. | Yes |

## 4. Reporting Caveats

- `weekly_store_sales_summary` (1 row) is stamped `2026-08-01` for the full week `2026-08-01`..`2026-08-07`.
- `bank_transactions` (8 rows, $24,339.35) spans `2026-08-02` to `2026-08-08` due to next-day settlement lag vs 7 `card_settlements` ($448.10).
- `pay_periods` (1 row) is dated `2026-08-14` with 0 `payroll_runs`; 7 `tip_pools` ($2,750.13) and 30 `tip_allocations` ($2,750.13) are already accrued.
- `water_filter_changes` (2 rows), `training_completions` (10 rows), and `survey_responses` (6 rows for 1 `customer_surveys`) all post on `2026-08-07`.