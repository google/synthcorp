# Store s06 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from released POS Z-reports (`pos_z_reports`) net of register discounts. |
| Daily Sales Flash | Preliminary intra-day revenue and exception summary across operating units. |
| Void Count | Sum of aborted register transactions recorded in `receipt_voids` and `pos_voids_raw`. |
| Register Reconciliation | Balancing record in `register_reconciliations` pairing tenders against terminal totals. |

## 2. Bespoke Metric Formulas

- **Store ZREL Net Sales** = SUM(`pos_z_reports.gross_sales` − discounts); evaluates to $582.89 for Store 6 (`store_id = 6`).
- **Store Flash Void Count** = COUNT(`receipt_voids.id`) matching terminal sessions; evaluates to 0 for Store 6.
- **Combined 8-Store Flash Revenue** = SUM(`zrel_net_sales`) across stores 1–8; sums exactly to $6,679.72 ($1,327.84 + $1,048.90 + $663.27 + $860.96 + $796.30 + $582.89 + $744.50 + $655.06).
- **Tender Variance Threshold** = ABS(SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.total`)); triggers review if difference exceeds $0.00.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Released register Z-report; terminal cleared and finalized | Yes |
| `OPEN` | Active register session in `register_sessions`; terminal unbatched | No |
| `VOID` | Transaction cancelled before payment; tracked in `receipt_voids` | No |

## 4. Reporting Caveats

- Store 6 operational totals across 2026-08-01 through 2026-08-05 span 400 tickets, 862 ticket items, 383 tender rows, and 10 Z-reports; flash figures represent the single reported day slice.
- All 8 flash stores report `void_count = 0` for the flash date, despite 90 total voids in `receipt_voids` across the full historical logging window.
- Flash sales exclude wholesale shipments (56 invoices, $16,800.00) and franchise reports (60 reports, $3,380.00).
- Register drawer counts (`cash_drawer_counts`: 108 rows) reconcile against `register_reconciliations` (108 rows) independently of preliminary flash publication.