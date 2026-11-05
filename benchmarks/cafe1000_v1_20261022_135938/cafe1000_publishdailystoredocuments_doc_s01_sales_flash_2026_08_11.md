# Store s01 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized from completed register tickets, excluding voids, discounts, and sales tax. |
| Daily Sales Flash | Intraday summary table (`view_daily_sales_flash_summary_*`) tracking preliminary net sales and void counts across stores. |
| Void Count | Sum of cancelled register lines or tickets logged in `pos_voids_raw` or `receipt_voids` prior to tender. |
| Z-Report | Final register balancing report stored in `pos_z_reports` and store-specific tables (`pos_s01_z_reports`). |

## 2. Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.price * quantity`) − SUM(`pos_discounts_raw.amount`) for finalized transactions; Store 1 daily flash reads $1,485.68.
- **Flash Void Count** = COUNT(`receipt_voids.id`) filtered by store and flash date; reads 0 across stores 1 through 8 in the flash summary.
- **Store 1 Historical Ticket Revenue** = SUM(`pos_s01_tickets.amount`); reads $13,245.16 across 1,319 tickets with an average ticket of $10.04.
- **Store 1 Historical Tendered Total** = SUM(`pos_s01_tenders.amount`); reads $14,118.90 across 1,277 records with an average tender of $11.06.

## 3. Status Code and Category Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Revenue-generating completed transaction | Yes |
| `VOID` | Cancelled line or ticket before tender (166 total rows in `receipt_voids`) | No |
| `REFUND` | Post-tender reversal (16 total rows in `refunds`, gross $72.00) | No |

## 4. Reporting Caveats

- Daily flash records zero voids for all 8 reported stores, even though enterprise tables contain 166 `receipt_voids` and 146 `pos_voids_raw`.
- Store 1 flash revenue of $1,485.68 reflects a single reporting date; cumulative register balancing comprises 30 `pos_s01_z_reports`.
- Tender reconciliation for Store 1 shows 1,277 tenders ($14,118.90) against 1,319 tickets ($13,245.16); unreconciled balances must be checked against `int_cash_variances`.
- Combined flash revenue across all 8 stores is $9,119.95 (s01: $1,485.68, s02: $1,471.53, s03: $1,111.10, s04: $858.73, s05: $1,065.28, s06: $1,068.03, s07: $1,047.77, s08: $1,011.83).