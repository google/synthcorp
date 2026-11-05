# Operations Glossary and Executive KPI Handbook

## 1. Terminology

| Term | Definition |
| --- | --- |
| Beverage Item | Any catalog row in `menu_items` (16 total items across 4 `menu_lines`) where `menu_items.is_beverage = 1`. |
| Milk Frothing Allowance | Fixed $0.35 (`0.35`) dairy and steam deduction applied per line item sold from the `'Latte & Specialty Drinks'` menu line. |
| Dial-in Shot | Espresso calibration pour logged as a POS receipt with `receipts.status_code = 'ZDIAL'`. |
| Shift Drink | Barista complimentary beverage logged as a POS receipt with `receipts.status_code = 'ZCOMP'`. |

## 2. Executive KPI Formulas (`daily_kpi_scorecard`)

- **Net Pour Margin** = `SUM(receipt_lines.line_total)` for items where `menu_items.is_beverage = 1` on receipts with `receipts.status_code = 'ZREL'` (which reflects net price after loyalty discounts) − (`0.35` × `COUNT(receipt_lines)` on `'ZREL'` receipts belonging to the `'Latte & Specialty Drinks'` menu line) − `SUM(menu_items.menu_price)` of every beverage line poured on `'ZDIAL'` receipts.
- **Dial-in Wastage Allowance** = `SUM(menu_items.menu_price)` of beverages (`menu_items.is_beverage = 1`) poured on receipts where `receipts.status_code = 'ZDIAL'`.
- **Shift Comp Ratio** = `COUNT(receipt_lines)` for beverages (`menu_items.is_beverage = 1`) on `'ZCOMP'` receipts ÷ `COUNT(receipt_lines)` for beverages (`menu_items.is_beverage = 1`) on `'ZREL'` receipts.

## 3. POS Receipt Status Encodings (`receipts.status_code`)

| Stored value | Meaning | Counts toward KPIs |
| --- | --- | --- |
| `'ZREL'` | Settled guest sale | Yes (Net Pour Margin revenue & frothing deduction, Shift Comp Ratio denominator) |
| `'ZVOID'` | Guest receipt cancelled before payment | No (excluded from all `daily_kpi_scorecard` metrics) |
| `'ZDIAL'` | Espresso grinder dial-in shot | Yes (Net Pour Margin deduction & Dial-in Wastage Allowance at `menu_items.menu_price`) |
| `'ZCOMP'` | Barista shift drink | Yes (Shift Comp Ratio numerator only) |

## 4. Reporting Caveats

- **Online channel isolation**: Online orders reside exclusively in `online_orders` and `online_order_items` under cost center `'online'` (1 of 4 `cost_centers`) and are never recorded in POS `receipts` or `receipt_lines`.
- **Valuation basis**: `'ZREL'` beverage lines use post-discount `receipt_lines.line_total`, whereas `'ZDIAL'` wastage always values drinks at full catalog `menu_items.menu_price` (catalog average $4.34 across 16 items).
- **Pre-open baseline**: As of `2026-08-01 04:00:00`, `receipts`, `receipt_lines`, `online_orders`, and `daily_kpi_scorecard` contain 0 rows.