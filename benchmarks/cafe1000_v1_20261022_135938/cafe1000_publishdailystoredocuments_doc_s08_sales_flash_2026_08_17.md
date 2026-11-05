# Store s08 Daily Sales Flash & Reconciliation Reference

Operational reference for store network daily revenue flash reporting, POS extract reconciliations, and audit figures.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Flash Report | Daily snapshot of net sales and void counts across corporate stores 1–8. |
| ZREL Net Sales | Revenue released from completed POS tickets net of discounts and voids. |
| Void Ticket | Transaction cancelled prior to tender completion; logged in `receipt_voids` / `pos_voids_raw`. |
| Tender Reconciliation | Alignment of `pos_tenders` to registered terminal Z-reports (`pos_z_reports`). |

## 2. Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = `SUM(pos_ticket_items_raw.amount) - SUM(pos_discounts_raw.amount)` for valid tickets where tender is reconciled.
- **Store Flash Void Count** = `COUNT(pos_voids_raw.id)` per store business day; zero tolerance variance threshold against `receipt_voids`.
- **Store s08 Flash Net Sales** = Exactly `$996.84` across 0 voids on the reporting flash date (`store_id = 8`).
- **Store s08 Cumulative Ticket Gross** = `$15,005.43` across 1,436 tickets (`pos_s08_tickets`), reconciled against `$16,031.70` tender gross across 1,388 tenders (`pos_s08_tenders`).

## 3. Daily Sales Flash Ground Truth (Stores 1–8)

| Store ID | ZREL Net Sales ($) | Void Count | Reconciled Status |
| --- | --- | --- | --- |
| 1 | 1674.65 | 0 | Counted |
| 2 | 1654.05 | 0 | Counted |
| 3 | 942.37 | 0 | Counted |
| 4 | 791.32 | 0 | Counted |
| 5 | 792.51 | 0 | Counted |
| 6 | 1090.38 | 0 | Counted |
| 7 | 1023.71 | 0 | Counted |
| 8 | 996.84 | 0 | Counted |

## 4. Status Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Final released net sales ready for financial flash. | Yes |
| `VOID` | Cancelled line or full transaction before drawer close. | No |
| `REFUND` | Customer refund recorded in `refunds` (32 rows, $168.00 gross). | No |

## 5. Reporting Caveats

- Store s08 ticket items count 3,458 rows totaling $15,472.25 gross; do not sum item gross directly without netting discounts.
- Network-wide daily flash reports contain 0 voids for the active snapshot date, whereas cumulative raw voids total 255 rows in `receipt_voids` (223 in `pos_voids_raw`).
- Operational windows for stores 1–8 POS Z-reports cover 2026-08-01 through 2026-08-16; queries for 2026-08-17 rely on staging views.