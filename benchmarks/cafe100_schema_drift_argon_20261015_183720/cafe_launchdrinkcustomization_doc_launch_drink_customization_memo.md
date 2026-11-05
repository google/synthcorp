# Drink Customization Launch Memo (Effective 2026-08-08 05:00:00)

Effective at Day 8 opening (2026-08-08 05:00:00), `receipt_lines` (3,240 rows, $13,807.00 gross across 1,596 `receipts` from 2026-08-01 to 2026-08-07) is altered via `ALTER TABLE receipt_lines ADD COLUMN milk_choice TEXT` with no `DEFAULT` and no historical backfill. `modifier_groups` (4 rows) adds `'milk_choice'` (`applies_to_beverages = 1`), and `modifier_options` (11 rows, $6.35 total, $0.58 average) adds three options.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Launch Cutoff | `2026-08-08 05:00:00` (Day 8 opening); separates Days 1–7 (`2026-08-01` to `2026-08-07`) from post-launch operations. |
| `milk_choice` | New `TEXT` column on `receipt_lines` and new group in `modifier_groups` (`applies_to_beverages = 1`). |
| Alternative Milk | Beverage lines where `receipt_lines.milk_choice IN ('oat', 'soy')`. |
| Pre-Launch Baseline | All 3,240 rows in `receipt_lines` (and `__snapshot_receipt_lines_v1`) recorded between `2026-08-01` and `2026-08-07`. |

## 2. Metrics & Price Formulas

- **Alternative-milk adoption share** = `COUNT(*) WHERE milk_choice IN ('oat', 'soy')` ÷ `COUNT(*) WHERE milk_choice IS NOT NULL` (or restricted to receipts on or after `2026-08-08 05:00:00`).
- **Normalized base beverage price** = `CASE WHEN milk_choice IN ('oat', 'soy') THEN unit_price - 0.70 ELSE unit_price END` on `receipt_lines`.

## 3. Milk Choice Encodings

| Stored value | Meaning | Price upcharge | Counts in adoption denominator | Counts as alternative milk |
| --- | --- | --- | --- | --- |
| `'regular'` | Standard dairy option (`modifier_options`) | +$0.00 | Yes (post-launch) | No |
| `'oat'` | Oat milk option (`modifier_options`) | +$0.70 | Yes (post-launch) | Yes |
| `'soy'` | Soy milk option (`modifier_options`) | +$0.70 | Yes (post-launch) | Yes |
| `NULL` | Days 1–7 beverage lines (no backfill) or non-beverage lines | $0.00 | No | No |

## 4. Reporting Caveats

- **No historical backfill**: All Days 1–7 beverage lines (`2026-08-01` through `2026-08-07`, 3,240 total `receipt_lines`) retain `milk_choice IS NULL` rather than `'regular'`.
- **Adoption understatement**: Computing alternative-milk share over all beverage lines without filtering for `milk_choice IS NOT NULL` (or receipts `>= '2026-08-08 05:00:00'`) includes Days 1–7 `NULL` rows in the denominator and severely understates adoption.
- **Embedded upcharge in `unit_price`**: Post-launch beverage `unit_price` in `receipt_lines` embeds the +$0.70 upcharge for `'oat'` and `'soy'`. Subtract $0.70 before comparing against pre-launch base prices in `menu_items` (16 rows, $4.34 average) or `receipt_lines` ($4.26 average).