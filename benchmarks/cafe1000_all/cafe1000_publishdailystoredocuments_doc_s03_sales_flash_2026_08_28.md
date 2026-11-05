# Store s03 Daily Sales Flash & Reconciliation Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register net revenue finalized on end-of-day Z-reports after item discounts. |
| Flash Sales | Preliminary operational day sales compiled prior to nocturnal ledger balancing. |
| Void Count | Total cancelled transactions logged via `receipt_voids` and register event logs. |
| Register Reconciliation | End-of-day cash drawer balancing logged in `register_reconciliations`. |

## Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) sourced from `pos_z_reports`; evaluated at $1,216.78 for Store 3 (`store_id = 3`).
- **Total Void Count** = COUNT(`void_id`) from `receipt_voids` / `pos_voids_raw`; threshold of 0 observed across all 8 reporting stores.
- **Store Gross Ticket Sales** = SUM(`total_amount`) from `pos_s03_tickets`; accumulates to $25,911.57 across 2,202 tickets (average ticket $11.77).
- **Tender Gross Settlement** = SUM(`tender_amount`) from `pos_s03_tenders`; reconciles to $27,519.17 across 2,129 tenders (average ticket $12.93).

## Status Encodings

| Stored Value | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `ZREL` | Reconciled register summary sales from closed Z-reports | Yes |
| `VOID` | Cancelled transaction recorded in `receipt_voids` (414 rows total) | No |
| `REFUND` | Settled return recorded in `refunds` (48 rows, $352.00 total) | No |
| `CLOSED` | Balanced shift session in `register_reconciliations` (504 rows) | Yes |

## Reporting Caveats

- Store 3 daily flash revenue is $1,216.78 with 0 voids; flash peer totals are Store 1 ($1,523.91), Store 2 ($1,685.49), Store 4 ($1,050.70), Store 5 ($1,210.57), Store 6 ($1,202.31), Store 7 ($1,137.72), Store 8 ($1,150.93), all with 0 voids.
- Store 3 operational POS records run from 2026-08-01 to 2026-08-27 across 54 rows in `pos_s03_z_reports`.
- Item line total in `pos_s03_ticket_items` is $26,675.10 (5,876 rows), exceeding ticket revenue ($25,911.57) before order discounts and tenders.
- Reconciliation requires pairing with `cash_drawer_counts` (504 records); unmatched shifts omit ZREL outputs from flash feeds.