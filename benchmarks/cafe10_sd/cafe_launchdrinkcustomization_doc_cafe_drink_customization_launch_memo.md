# Cafe Drink Customization Launch Memo (`doc_cafe_drink_customization_launch_memo.md`)

Effective Day 8 (`2026-08-08` at `04:30:00`, prior to opening). Pre-launch baseline (`2026-08-01` through `2026-08-07`): 1,514 `receipts` ($13,637.65 gross, $9.01 avg), 3,071 `receipt_lines` ($13,949.00 gross, $4.54 avg), 16 `menu_items`, and 100 `loyalty_members`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| `milk_choice` | Nullable `TEXT` column added via `ALTER TABLE receipt_lines ADD COLUMN milk_choice TEXT` with no `DEFAULT` and no `CHECK` constraint. |
| `oat_soy_upcharge` | Fixed $0.70 surcharge embedded directly into `receipt_lines.unit_price` for `'oat'` and `'soy'` selections; `menu_items.menu_price` is unchanged. |
| Zero-Backfill Policy | All 3,071 historical `receipt_lines` from Days 1–7 (`receipts.business_date < '2026-08-08'`) are never backfilled and retain `milk_choice IS NULL`. |

## 2. Pricing & Discount Formulas

- **Regular Beverage Unit Price** = `menu_items.menu_price` WHERE `menu_items.is_beverage = 1` AND `receipt_lines.milk_choice = 'regular'`.
- **Upcharged Beverage Unit Price** = `menu_items.menu_price + 0.70` WHERE `menu_items.is_beverage = 1` AND `receipt_lines.milk_choice IN ('oat', 'soy')`.
- **Loyalty Discount Amount** = `ROUND(0.10 * receipt_lines.unit_price * receipt_lines.quantity, 2)` for 10% loyalty beverage discounts (computed after the $0.70 upcharge is embedded in `unit_price`).
- **Line Total** = `ROUND(receipt_lines.unit_price * receipt_lines.quantity - receipt_lines.discount_amount, 2)`.

## 3. Milk Choice Encodings

| Stored value | Meaning | Counts toward $0.70 upcharge |
| --- | --- | --- |
| `'regular'` | Standard dairy milk (`menu_items.is_beverage = 1`, `business_date >= '2026-08-08'`). | No |
| `'oat'` | Oat milk customization (`menu_items.is_beverage = 1`, `business_date >= '2026-08-08'`). | Yes |
| `'soy'` | Soy milk customization (`menu_items.is_beverage = 1`, `business_date >= '2026-08-08'`). | Yes |
| `NULL` | Food/pastry lines (`menu_items.is_beverage = 0`) on all dates, plus all 3,071 pre-launch `receipt_lines` (`business_date < '2026-08-08'`). | No |

## 4. Reporting Caveats

- **Oat/Soy Share Denominator**: Computing `'oat'`/`'soy'` share across the 14-day window (`2026-08-01` to `2026-08-14`) understates share if pre-launch `NULL` beverage lines are included; always filter to `receipts.business_date >= '2026-08-08'` AND `menu_items.is_beverage = 1`.
- **Unit Price Comparisons**: Pre/post-launch `receipt_lines.unit_price` comparisons for beverages must adjust for the $0.70 upcharge baked into `unit_price` when `milk_choice IN ('oat', 'soy')`.
- **Pre-Launch Snapshot**: `__snapshot_receipt_lines_v1` preserves the exact 3,071 pre-launch rows ($13,949.00 gross) prior to `2026-08-08`.