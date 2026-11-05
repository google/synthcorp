# Weekly Operations Review — Week 2 (2026-08-08 to 2026-08-14)

Published at `2026-08-14 16:00:00` (`doc_cafe_weekly_operations_review_week_2.md`) covering the 7-day window following the `milk_choice` launch. Across the full 14-day operational window (`2026-08-01` to `2026-08-14`), the database holds 3,077 `receipts` ($28,889.80), 6,332 `receipt_lines` ($29,536.50), 28 `register_reconciliations`, and 14 `daily_sales_summary` rows ($28,327.02).

## 1. Terminology

| Term | Definition |
| --- | --- |
| `net_pour_margin` | Daily gross beverage and food margin after standard pour cost (`weekly_net_pour_margin_total` = $10,925.50). |
| `dial_in_wastage_allowance` | Permitted daily espresso calibration wastage (`weekly_dial_in_wastage_allowance` = $92.00). |
| `shift_comp_ratio` | Ratio of comped/discounted value to gross sales across shifts (`avg_shift_comp_ratio` = 0.0106). |
| `milk_choice` | Line-item modifier introduced for Week 2 (`2026-08-08` through `2026-08-14`); prior state captured in `__snapshot_receipt_lines_v1` (3,071 rows, $13,949.00). |

## 2. Week 2 Metrics & KPIs (2026-08-08 .. 2026-08-14)

- **Weekly Sales Breakdown**: `weekly_gross_subtotal` = $14,958.15, `weekly_loyalty_discounts` = $330.15, `weekly_tax_total` = $1,271.49, and `weekly_total_sales` = $16,229.64.
- **Tender Breakdown**: `weekly_card_sales` = $9,009.50, `weekly_mobile_pay_sales` = $4,893.95, and `weekly_cash_sales` = $2,326.19.
- **Net Pour Margin**: `weekly_net_pour_margin_total` = $10,925.50 (`avg_daily_net_pour_margin` = $1,560.79 across `days_in_week` = 7).
- **Dial-In Wastage Allowance**: `weekly_dial_in_wastage_allowance` = $92.00 (`avg_daily_dial_in_wastage_allowance` = $13.14).
- **Shift Comp Ratio**: `avg_shift_comp_ratio` = 0.0106.

## 3. Receipt Status & Register Encodings

| Stored value | Meaning | Counts toward `total_sales` |
| --- | --- | --- |
| `ZREL` | Released and settled receipt; `weekly_zrel_receipt_count` = 1,483 in Week 2. | Yes |
| `ZVOID` | Voided receipt; `weekly_zvoid_receipt_count` = 31 in Week 2. | No |

| `register_id` | `register_code` | `location` | `recon_days` | `weekly_cash_expected` | `weekly_cash_counted` | `weekly_over_short` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `REG1` | front counter left | 7 | $1,208.37 | $1,210.37 | $2.00 |
| 2 | `REG2` | front counter right | 7 | $1,117.82 | $1,119.57 | $1.75 |

## 4. Reporting Caveats

- `weekly_cash_expected` across `REG1` ($1,208.37) and `REG2` ($1,117.82) sums to `weekly_cash_sales` ($2,326.19); physical count (`weekly_cash_counted` = $2,329.94) yields a combined `weekly_over_short` of +$3.75.
- Pre-launch Week 1 (`2026-08-01` to `2026-08-07`) line-item baselines are preserved in `__snapshot_receipt_lines_v1` (3,071 rows, $13,949.00 gross, $4.54 average).
- Static reference tables (`menu_items` = 16 rows, `loyalty_members` = 100 rows, `employees` = 8 rows, `suppliers` = 3 rows) are anchored at `2026-08-01`.