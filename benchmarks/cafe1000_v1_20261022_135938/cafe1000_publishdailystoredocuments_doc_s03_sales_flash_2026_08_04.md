# Store s03 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net daily register revenue from POS Z-reports after deductions and discounts. |
| Flash Report | Daily operational summary reporting preliminary net sales and void counts prior to final ledger post. |
| Void Count | Total voided transaction items captured during the operating cycle. |

## 2. Metric Formulas

- **ZREL Net Sales** = SUM(`net_amount`) from `pos_z_reports` filtered by store; evaluates to $548.83 for store 3 (s03).
- **Void Count** = COUNT(`void_id`) from `pos_voids_raw` or `receipt_voids` for the store business date; evaluates to 0 for store 3.
- **Average Ticket Amount** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s03_tickets`; equals $9.88 across 252 tickets ($2,488.69 total).
- **Tender Variance** = SUM(`tender_amount`) from `pos_s03_tenders` ($2,651.67 across 243 rows) minus ticket total ($2,488.69).

## 3. Status Encodings

| Stored value | Meaning | Included in ZREL Sales |
| --- | --- | --- |
| `ZREL` | Daily register close summary reconciliation | Yes |
| `CLOSED` | Completed register session in `register_sessions` (72 total) | Yes |
| `VOID` | Cancelled register ticket or line item | No |

## 4. Reporting Caveats

- Flash reporting table `view_daily_sales_flash_summary_*` produces 8 store rows daily; store 3 reflects $548.83 net sales and 0 voids.
- Store 3 net sales ($548.83) rank lowest among stores 1–8 (Store 1: $1,079.17, Store 2: $1,013.13, Store 5: $827.38, Store 6: $821.73, Store 7: $801.35, Store 4: $757.80, Store 8: $681.91).
- `pos_s03_z_reports` contains 6 rows covering operating dates 2026-08-01 through 2026-08-03.
- Raw ticket item count in `pos_s03_ticket_items` is 595 rows ($2,556.25 gross) against 252 total tickets.