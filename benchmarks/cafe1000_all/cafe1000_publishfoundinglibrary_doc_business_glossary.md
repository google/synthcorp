# Operations Glossary & KPI Handbook Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Net Pour Margin | Margin on settled guest drinks deducting milk frothing costs and dial-in bean waste. |
| Dial-in Wastage | Menu price value of espresso grinder calibration shots. |
| Shift Comp Ratio | Proportion of barista shift drink lines relative to settled guest beverage lines. |
| Royalty Base | Franchise net sales calculated after promotional discounts and prior to tax. |
| Delivery Net Revenue | Remitted partner payouts from delivery partners, not gross order value. |

## 2. Metric Formulas

- **Net Pour Margin**: `SUM(receipt_lines.line_total)` for beverage lines on `ZREL` receipts minus `0.35 * COUNT(receipt_lines.line_id)` for 'Latte & Specialty Drinks' lines on `ZREL` receipts minus `SUM(menu_items.menu_price)` for beverage lines on `ZDIAL` receipts.
- **Dial-in Wastage Allowance**: `SUM(menu_items.menu_price)` for beverage lines on `ZDIAL` receipts.
- **Shift Comp Ratio**: `COUNT(receipt_lines.line_id)` on `ZCOMP` beverage lines ÷ `COUNT(receipt_lines.line_id)` on `ZREL` beverage lines.
- **Chain Net Sales**: Company store `subtotal` on `ZREL` receipts + franchise daily `net_sales` across 12 franchisees; excludes wholesale accounts and ecommerce.
- **Same-Store Sales**: Net sales comparisons filtered strictly to stores open for the full comparison period across the 20 store network.

## 3. Receipt Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Settled guest sale | Yes |
| `ZVOID` | Guest receipt cancelled before payment | No |
| `ZDIAL` | Espresso grinder dial-in shot | No |
| `ZCOMP` | Barista shift drink | No |

## 4. Reporting Caveats

- Wholesale orders (40 accounts) and online orders are excluded from Chain Net Sales.
- Delivery revenue reflects partner net payouts across the 2 delivery partners; do not report gross order totals.
- The $0.35 `milk_frothing_allowance` applies strictly to 'Latte & Specialty Drinks' on `ZREL` tickets.
- Same-Store Sales must omit stores not continuously active for the entire comparative reporting window.