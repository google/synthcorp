# Operations Glossary and Executive KPI Handbook

Baseline database state at `2026-08-01 04:30:00`: 2 `registers`, 16 `menu_items` (total menu price $74.50, average $4.66), 100 `loyalty_members` (`2026-08-01`), 8 `employees` (`2026-08-01`), 3 `suppliers`, and 56 `shift_assignments` (`2026-08-01` to `2026-08-14`). `receipts`, `receipt_lines`, `register_reconciliations`, and `daily_sales_summary` contain 0 rows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Beverage Item | Row in `menu_items` where `is_beverage = 1`. |
| Specialty Drink | Row in `menu_items` where `menu_line = 'Latte & Specialty Drinks'`. |
| Milk Frothing Allowance | Fixed $0.35 deduction per specialty drink line on settled sales (`ZREL`). |
| Dial-in Shot | Espresso grinder calibration shot rung up between 5:30 AM and 6:00 AM under status `ZDIAL`. |
| Shift Drink | Complimentary barista beverage rung up at 10:00 AM under status `ZCOMP`. |

## 2. Executive KPIs (`daily_sales_summary`)

- **Net Pour Margin** = `SUM(receipt_lines.line_total)` for items with `menu_items.is_beverage = 1` on `'ZREL'` receipts − (`0.35` × `COUNT(receipt_lines)` on `'ZREL'` receipts joined to `menu_items` where `menu_items.menu_line = 'Latte & Specialty Drinks'`) − `SUM(menu_items.menu_price * receipt_lines.quantity)` for items with `menu_items.is_beverage = 1` on `'ZDIAL'` receipts.
- **Dial-in Wastage Allowance** = `SUM(menu_items.menu_price * receipt_lines.quantity)` for items with `menu_items.is_beverage = 1` on `'ZDIAL'` receipts.
- **Shift Comp Ratio** = `CAST(COUNT(receipt_lines on 'ZCOMP' receipts where menu_items.is_beverage = 1) AS REAL) / COUNT(receipt_lines on 'ZREL' receipts where menu_items.is_beverage = 1)`.

## 3. Receipt Status Encodings (`receipts.status_code`)

| Stored value | Meaning | Counts toward settled sales |
| --- | --- | --- |
| `'ZREL'` | Settled guest sale; `payment_method` in (`'Cash'`, `'Card'`, `'Mobile Pay'`). | Yes |
| `'ZVOID'` | Guest receipt cancelled before payment; retains `receipt_lines` and computed `subtotal`, `tax_amount`, `total_amount`, with `payment_method = NULL`. | No |
| `'ZDIAL'` | Grinder calibration shot (5:30 AM–6:00 AM); `subtotal = 0.0`, `tax_amount = 0.0`, `total_amount = 0.0`, `payment_method = NULL`. | No |
| `'ZCOMP'` | Barista shift drink (10:00 AM); `subtotal = 0.0`, `tax_amount = 0.0`, `total_amount = 0.0`, `payment_method = NULL`. | No |

## 4. Reporting Caveats

- `receipt_lines.line_total` on `'ZREL'` receipts is stored net of loyalty discounts; do not subtract discounts again.
- `'ZDIAL'` and `'ZCOMP'` headers store `0.0` totals; value `'ZDIAL'` wastage using `menu_items.menu_price * receipt_lines.quantity`.
- `'ZVOID'` receipts retain non-zero `subtotal`, `tax_amount`, and `total_amount`; always filter by `status_code = 'ZREL'` for guest revenue.
- Milk frothing allowance (`$0.35`) multiplies by the count of qualifying `receipt_lines` rows on `'ZREL'` receipts, not `receipt_lines.quantity`.