# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales derived from register closure Z-reports in `pos_z_reports` / daily flash tables. |
| Void Count | Total voided transactions or line cancellations recorded in `receipt_voids` / `pos_voids_raw`. |
| Daily Flash | Preliminary daily register reconciliation metric covering reporting units (stores 1–8). |

## Bespoke Metrics

- **ZREL Net Sales** = `SUM(zrel_net_sales)` reported from daily register closures. Store 5 flash is $1,115.07 (flash cohort total: $8,631.31 across stores 1–8).
- **Void Count** = `COUNT(void_id)` from `receipt_voids`; flash reporting records 0 voids for store 5 (0 across all 8 flash stores).
- **Store 5 Average Ticket** = `pos_s05_tickets.gross_revenue` ÷ `pos_s05_tickets.volume`; evaluates to $10.31 across 1,077 operational tickets ($11,107.79 gross).
- **Tender Variance Ratio** = (`pos_s05_tenders.amount` − `pos_s05_tickets.amount`) ÷ `pos_s05_tickets.amount`; Store 5 total tenders equal $11,744.56 across 1,040 records.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Register Z-report reconciled transaction total. | Yes |
| `VOID` | Cancelled pre-settlement line item or ticket. | No |
| `REFUND` | Settled transaction reversal logged in `refunds`. | No |

## Reporting Caveats

- Store 5 daily flash records $1,115.07 in `zrel_net_sales` and 0 voids; cumulative operational history contains 26 rows in `pos_s05_z_reports` (2026-08-01 through 2026-08-13).
- Flash void count is 0 for all reporting stores (stores 1 through 8), while system-wide `receipt_voids` contains 210 rows and `pos_voids_raw` contains 183 rows.
- Store 5 ticket volume (1,077 tickets, $11,107.79) differs from tender volume (1,040 tenders, $11,744.56) due to multi-item consolidation and gratuity additions.
- Flash figures reflect unadjusted end-of-day register pulls; final GL audit postings occur via `journal_entries` during month-end reconciliation.