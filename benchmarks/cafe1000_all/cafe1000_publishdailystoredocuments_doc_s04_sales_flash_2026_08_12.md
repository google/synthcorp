# Store s04 Daily Sales Flash & Reconciliation Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report End-of-Day Release metric representing reconciled daily net sales from closed register batches. |
| Daily Sales Flash | Daily preliminary revenue reporting extracted from register batch summaries prior to GL journalization. |
| Register Reconciliation | Daily audit matching `cash_drawer_counts` against `pos_s04_tenders` across completed sessions. |
| Void Count | Sum of cancelled transactions or voided line items recorded in `receipt_voids` and `pos_voids_raw`. |

## 2. Metrics & Formulas

- **Flash ZREL Net Sales** = `SUM(zrel_net_sales)` from daily flash extract; evaluates to $1,142.70 for Store s04 (Store 4).
- **Total Void Count** = `COUNT(receipt_void_id)` from `receipt_voids`; evaluates to 0 voids for Store s04 flash report.
- **Store Historical Ticket Average** = `SUM(pos_s04_tickets.gross_amount)` ÷ `COUNT(pos_s04_tickets.ticket_id)`; evaluates to $10.23 across 946 tickets ($9,674.91 total).
- **Item Average Ticket** = `SUM(pos_s04_ticket_items.amount)` ÷ `COUNT(pos_s04_ticket_items.item_id)`; evaluates to $4.44 across 2,242 line items ($9,953.75 total).

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Reconciled register batch net sales released for reporting. | Yes |
| `VOID` | Cancelled transaction recorded in `receipt_voids` (181 database rows). | No |
| `RECON` | Register session closed with completed reconciliation (`register_reconciliations`). | Yes |

## 4. Reporting Caveats

- Store s04 operational data covers 22 `pos_s04_z_reports` between 2026-08-01 and 2026-08-11; flash net sales of $1,142.70 represents the isolated single-day snapshot.
- Recorded tenders in `pos_s04_tenders` total 897 records ($10,179.84, average $11.35), exceeding ticket sales due to tip allocations and split tender configurations.
- Enterprise daily sales flash benchmarks range from $861.23 (Store 7) to $1,381.66 (Store 2); Store 4 ranks fourth among the 8 active flash reporting units.
- Cash drawer reconciliations draw from 216 system-wide `register_reconciliations` rows; unclosed sessions omit drawer over/short entries from the flash.