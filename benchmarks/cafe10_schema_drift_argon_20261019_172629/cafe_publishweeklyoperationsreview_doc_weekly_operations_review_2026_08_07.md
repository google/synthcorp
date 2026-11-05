# Cafe Weekly Operations Review — Week 1 (2026-08-01 to 2026-08-07)

Published at `2026-08-07 16:00:00` (`doc_cafe_weekly_operations_review_week_1.md`, 7 days). Total database volume: 1,514 `receipts` ($13,637.65 gross), 3,071 `receipt_lines` ($13,949.00 gross), 7 `daily_sales_summary` rows, 14 `register_reconciliations`, 16 `menu_items`, 100 `loyalty_members`, 8 `employees`, 3 `suppliers`, and 56 `shift_assignments` (`2026-08-01` to `2026-08-14`).

## 1. Terminology & KPIs

| Term | Definition |
| --- | --- |
| `net_pour_margin` | Net beverage and food margin after loyalty discounts (`weekly_net_pour_margin_total` = $9,331.57; daily avg = $1,333.08). |
| `dial_in_wastage_allowance` | Permitted calibration wastage metric (`weekly_dial_in_wastage_allowance` = 142.0; daily avg = 20.29). |
| `shift_comp_ratio` | Ratio of voided/comped tickets to released sales (`avg_shift_comp_ratio` = 0.0118). |
| `loyalty_discounts` | Promotional reductions applied to member tickets (`weekly_loyalty_discounts` = $306.38). |

## 2. Weekly Sales & Metric Formulas

- **Gross Subtotal** = $13,368.87 across 7 `daily_sales_summary` rows ($1,909.84 daily average).
- **Total Sales** (`total_sales`) = `weekly_gross_subtotal` ($13,368.87) + `weekly_tax_total` ($1,136.54) = $14,505.41.
- **Tender Breakdown** = `weekly_card_sales` ($7,829.80) + `weekly_mobile_pay_sales` ($4,652.08) + `weekly_cash_sales` ($2,023.53) = $14,505.41.
- **Register Over/Short** = `weekly_cash_counted` − `weekly_cash_expected` across `register_reconciliations`.

## 3. Receipt Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Released and settled receipt (1,423 weekly receipts). | Yes |
| `ZVOID` | Voided receipt excluded from net sales (29 weekly receipts). | No |

## 4. Register Reconciliations (7 Days)

| `register_id` | `register_code` | `location` | `weekly_cash_expected` | `weekly_cash_counted` | `weekly_over_short` |
| --- | --- | --- | --- | --- | --- |
| 1 | `REG1` | front counter left | $867.58 | $870.58 | $3.00 |
| 2 | `REG2` | front counter right | $1,155.95 | $1,153.20 | -$2.75 |

## 5. Reporting Caveats

- Raw `receipts` contains 1,514 rows ($13,637.65 gross, $9.01 avg), whereas `daily_sales_summary` aggregates only the 1,423 `ZREL` receipts ($13,368.87 gross subtotal) and tracks 29 `ZVOID` receipts; 62 receipts in `receipts` carry statuses outside `ZREL`/`ZVOID`.
- Raw `receipt_lines` totals $13,949.00 across 3,071 rows ($4.54 avg) before `loyalty_discounts` ($306.38) and non-`ZREL` filtering.
- Combined `weekly_cash_expected` across `REG1` and `REG2` ($867.58 + $1,155.95) equals `weekly_cash_sales` ($2,023.53); net cash variance is +$0.25.
- Week 2 review (`doc_cafe_weekly_operations_review_week_2.md`, `2026-08-08` to `2026-08-14`) publishes on Day 14 following the `milk_choice` launch.