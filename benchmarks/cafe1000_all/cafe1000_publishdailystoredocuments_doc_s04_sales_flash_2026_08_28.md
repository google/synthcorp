# Store s04 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized on POS register Z-reports after discounts and voids. |
| Daily Sales Flash | Daily preliminary revenue summary captured across stores 1–8 via `view_daily_sales_flash_summary_*`. |
| Ticket Void | Cancelled transaction recorded in `receipt_voids` (network: 414 rows) and `pos_voids_raw` (network: 373 rows). |
| Register Reconciliation | Daily drawer balance audit logging actual cash vs POS terminal expecteds in `register_reconciliations`. |

## 2. Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) from POS terminal register closings (`pos_s04_z_reports` / `view_daily_sales_flash_summary_*`). Store 4 flash is exactly `1050.7` (network total for stores 1–8: `10178.40`).
- **Flash Void Count** = COUNT(`receipt_voids.void_id`) matching the sales date. Store 4 flash records `0` voids.
- **Store 4 Ticket Revenue** = SUM(`pos_s04_tickets.total_amount`), tracking 2,242 tickets at an average ticket of $11.64 ($26,094.90 gross total).
- **Store 4 Tendered Amount** = SUM(`pos_s04_tenders.amount`), totaling $27,595.14 across 2,147 tender records (average $12.85).

## 3. Status and Category Encodings

| Stored value | Meaning | Counts toward flash sales |
| --- | --- | --- |
| `ZREL` | Released register reconciliation net sales report. | Yes |
| `VOID` | Cancelled line or ticket before payment finalization. | No |
| `REFUND` | Settled line reversal logged in `refunds` (48 rows total). | No |

## 4. Reporting Caveats

- Store s04 operational timestamps use `America/Los_Angeles`; daily flash partitions cutoff at register close prior to midnight.
- Each `view_daily_sales_flash_summary_*` snapshot aggregates exactly 8 active reporting store IDs (stores 1 through 8).
- POS Z-reports for store s04 (`pos_s04_z_reports`) comprise 54 batches across the operational window 2026-08-01 through 2026-08-27.
- Store 4 line items in `pos_s04_ticket_items` total 5,910 rows ($26,881.85 gross, average $4.55); line-level totals exceed ticket totals prior to discount reconciliation.