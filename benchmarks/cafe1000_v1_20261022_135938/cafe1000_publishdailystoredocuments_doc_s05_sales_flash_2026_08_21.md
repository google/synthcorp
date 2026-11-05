# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Zero-rated net sales total recognized directly from register Z-reports. |
| Sales Flash | Unaudited intraday revenue summary compiled across active POS units. |
| Register Reconciliation | Comparison of physical drawer cash and card processor batches against POS session totals (`register_reconciliations`). |
| Void Count | Sum of cancelled transactions or voided lines logged prior to tender completion (`void_count`). |

## Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = `SUM(zrel_net_sales)` from flash snapshots; Store 5 records $1299.16 against an eight-store network sum of $10223.58.
- **Void Count** = `SUM(void_count)`; daily flash threshold is 0 for store 5 across the flash reporting snapshot.
- **Average Store Ticket** = `pos_s05_tickets.gross_revenue` ÷ `pos_s05_tickets.volume`; Store 5 averages $10.94 across 1,707 tickets ($18,672.07 total).
- **Z-Report Session Volume** = `COUNT(pos_s05_z_reports)`; Store 5 logged 40 Z-reports across the window 2026-08-01 through 2026-08-20.

## Status Encodings

| Stored Value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Valid daily net sales release extracted from closed POS sessions | Yes |
| `ACTIVE_L2` | Secondary active operational tier for store register reconciliation | Yes |
| `VOID` | Cancelled order or item transaction logged in `receipt_voids` | No |

## Reporting Caveats

- Store 5 daily sales flash reports $1299.16 net sales with 0 voids, though system-wide POS tables log 316 `receipt_voids` and 283 `pos_voids_raw`.
- Store 5 tender totals in `pos_s05_tenders` (1,649 records, $19,785.68) exceed ticket sales ($18,672.07) due to tip line additions and split payments.
- Operating window for `pos_s05_z_reports` closes on 2026-08-20, prior to the simulation timestamp of 2026-08-21 15:30:00.
- Daily sales flash isolates corporate stores 1–8; the 12 franchise operators report separately via `franchise_daily_sales_reports` (240 rows, $13,976.00 gross).