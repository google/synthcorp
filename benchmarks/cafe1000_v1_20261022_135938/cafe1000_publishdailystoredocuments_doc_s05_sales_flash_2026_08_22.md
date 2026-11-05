# Store s05 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Revenue flash metric extracted from reconciled register Z-reports and finalized sales lines. |
| Daily Sales Flash | Intraday operational summary across stores 1 through 8 from `view_daily_sales_flash_summary_*`. |
| Register Reconciliation | Daily audit record in `register_reconciliations` balancing drawer counts against tenders. |
| Ticket Void | Full pre-tender transaction nullification tracked in `receipt_voids` and `pos_voids_raw`. |

## 2. Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) per store; Store 5 records $1,234.55 in the active flash reporting batch.
- **Void Count** = SUM(`void_count`) from POS ticket streams; Store 5 reflects 0 voids for the flash reporting period.
- **Store Average Ticket** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets`; Store 5 benchmark is $11.14 across 1,793 tickets ($19,971.23 total).
- **Tender Reconciliation Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_tickets.gross_amount`); flagged when variance deviates from $0.00.

## 3. Status Code and Category Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Released register Z-report batch; locked for flash reporting. | Yes |
| `COMPLETED` | Fully settled ticket; applies to 1,735 tenders in `pos_s05_tenders`. | Yes |
| `VOID` | Cancelled register ticket; 330 entries logged in `receipt_voids`. | No |
| `ACTIVE_L2` | Active store classification across corporate retail properties. | Yes |

## 4. Reporting Caveats

- Store s05 has 42 register sessions logged in `pos_s05_z_reports` between 2026-08-01 and 2026-08-21.
- Flash tender totals ($21,195.31 from 1,735 records) exceed ticket sales totals ($19,971.23 from 1,793 records) due to split tenders and tip allocations.
- Raw staging void counts (`pos_voids_raw` = 297) differ from normalized void counts (`receipt_voids` = 330).
- Records stuck in synchronization failures (`pos_sync_errors` = 10 rows) are omitted from the flash table until processed.