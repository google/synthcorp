# Store s08 Daily Sales Flash & Revenue Reconciliation

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS Z-report released net sales finalized at daily register reconciliation. |
| Sales Flash | Operational summary reporting daily ZREL net sales and void counts across retail stores. |
| Void Count | Sum of transaction cancellations prior to tender completion; tracked in `receipt_voids` and `pos_voids_raw`. |
| Tender Total | Gross payment amount collected across registers, recorded in `pos_s08_tenders`. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from closed register reconciliation batches; evaluates to 1108.94 for Store 8 (`store_id = 8`).
- **Void Count** = COUNT(`void_count`) from void audit logs; evaluates to 0 across all 8 reporting stores in the daily flash snapshot.
- **Store 8 Average Ticket** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`); evaluates to $9.07 ($5,687.95 across 627 tickets).
- **Store 8 Average Tender** = SUM(`pos_s08_tenders.amount`) ÷ COUNT(`pos_s08_tenders.tender_id`); evaluates to $9.98 ($6,040.56 across 605 records).

## Status Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Reconciled register net revenue line item. | Yes |
| `VOID` | Cancelled ticket or line item; excluded from net sales. | No |
| `REFUND` | Processed customer return (`refunds` total: 16 rows, $72.00). | No |

## Reporting Caveats

- Store 8 (`store_id = 8`) daily flash records `zrel_net_sales` of 1108.94 and `void_count` of 0 against 627 total tickets.
- All 8 network stores reported 0 voids in the daily extract, despite 101 records in `pos_voids_raw` and 122 records in `receipt_voids`.
- Store 8 register history contains 14 Z-reports in `pos_s08_z_reports` covering 2026-08-01 to 2026-08-07.
- Store 8 gross sales tickets total $5,687.95 (627 tickets) while tenders total $6,040.56 (605 transactions) and items total $5,868.50 (1,363 rows).