# Ana Menu Price Elasticity and Promotional Lift Evaluation

Operational evaluation for the `sbx_ana` analytics workspace across 26 stores, covering POS receipts from 2026-08-01 through 2026-08-17.

## Terminology

| Term | Definition |
| --- | --- |
| Test Store | POS location assigned re-priced menu lines via `tmp_menu_reprice_20260810` (6 items). |
| Control Store | Store maintaining baseline pricing in `menu_item_price_history` (22 rows, $253.00 total base). |
| Lift Redemption | Promotional discount redemption logged under `promotion_redemptions` (3,736 rows) across 2 active promotions. |
| Modifier Attachment | Add-on options recorded in `receipt_line_modifiers` (23,474 rows, $17,155.15 gross revenue). |

## Bespoke Metric Formulas

- **Promotional Lift Rate** = COUNT(`promotion_redemptions.redemption_id`) ÷ COUNT(`receipts.receipt_id`); evaluates across 12,953 total receipts ($137,621.58 gross revenue).
- **Average Item Net Margin** = (`receipt_lines.line_amount` − COGS) ÷ `receipt_lines.line_amount`; line baseline averages $4.50 across 31,502 `receipt_lines`.
- **Modifier Contribution Rate** = SUM(`receipt_line_modifiers.amount`) ÷ SUM(`receipt_lines.line_amount`); modifiers average $0.73 per attached modifier across 11 options.
- **Price Override Variance** = (`tmp_menu_reprice_20260810.price` − `pos_menu_raw.price`) ÷ `pos_menu_raw.price`; benchmarked against 16 menu items ($71.00 menu item catalog base).

## Category & Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `sbx_ana_menu_elasticity` | Primary test store price elasticity evaluation dataset (0 rows populated). | Yes |
| `sbx_ana_menu_elasticity_prices` | Elasticity price test variation tracking table (0 rows populated). | Yes |
| `sbx_ana_promo_lift_test` | Promotional treatment group store metrics (0 rows populated). | Yes |
| `sbx_ana_promo_lift_control` | Promotional non-treatment benchmark store metrics (0 rows populated). | Yes |

## Reporting Caveats

- `sbx_ana` family models currently hold 0 rows; queries must source underlying raw transactions from `receipts` (12,953 rows) or `stg_pos_tickets` (6,273 rows).
- Unified modeling in `int_receipts_unified` covers only 2026-08-08 through 2026-08-16; earlier records (2026-08-01 to 2026-08-07) reside in raw POS partitions.
- Repricing pilot `tmp_menu_reprice_20260810` has 6 rows ($21.25 total value, $3.54 average ticket) and applies strictly from 2026-08-10 onward.
- DoorDash (969 orders) and UberEats (897 orders) delivery partner tickets bypass in-store POS menu item elasticity testing.