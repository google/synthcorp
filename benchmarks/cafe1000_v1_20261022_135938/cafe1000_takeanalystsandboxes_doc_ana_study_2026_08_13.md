# sbx_ana Menu Price Elasticity and Promotional Lift Reference

## Terminology

| Term | Definition |
| --- | --- |
| Test Store | Target unit receiving promotional reprice schedules under `sbx_ana` evaluation. |
| Control Store | Matched baseline store for price elasticity comparison. |
| Reprice Run | Item-level adjustment record populated in `tmp_menu_reprice_20260810`. |
| Promo Lift | Incremental sales impact captured in `mkt_mart_promo_lift`. |

## Bespoke Metric Formulas

- **Promo Gross Lift** = SUM(`promo_lift_amount`) from `mkt_mart_promo_lift`; baseline threshold is $1,810.61 across 8 store records ($226.33 average).
- **Discount Depth** = SUM(`discount_amount` from `pos_discounts_raw`) / SUM(`item_price` from `pos_ticket_items_raw`), reading 4,898 raw discounts totaling $2,832.95 against 20,092 item lines ($89,236.75).
- **Reprice Average Ticket** = SUM(`price` from `tmp_menu_reprice_20260810`) / COUNT(*), reading 6 rows for $21.25 gross ($3.54 average ticket).
- **Price Shift Depth** = SUM(`new_price` from `menu_item_price_history`) / COUNT(*), reading 22 historical price rows totaling $253.00 ($11.50 average) across 16 `menu_items`.

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Validated active loyalty member release state in daily audit views | Yes |

## Reporting Caveats

- Tables `sbx_ana_menu_elasticity`, `sbx_ana_menu_elasticity_prices`, `sbx_ana_promo_lift_test`, and `sbx_ana_promo_lift_control` contain 0 rows; source queries directly from production marts.
- Marketing lift observations in `mkt_mart_promo_lift` are strictly restricted to 8 rows dated 2026-08-12.
- Total catalog scope is constrained to 16 menu items and 2 promotional campaigns (`promotions`) with 2,855 total redemptions in `promotion_redemptions`.
- Price change history in `menu_item_price_history` covers only 22 revisions and 1 pending record in `price_change_requests`.