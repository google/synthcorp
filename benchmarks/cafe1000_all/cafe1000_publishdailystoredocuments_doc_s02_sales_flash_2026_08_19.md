# Store s02 Daily Sales Flash & POS Reconciliation Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue confirmed via POS terminal Z-report closure (`pos_z_reports`, `pos_s02_z_reports`), excluding taxes. |
| Daily Sales Flash | Daily pre-GL operational summary of store-level `zrel_net_sales` and `void_count`. |
| Register Session | Cashier operational drawer cycle tracked across `register_sessions` and `register_reconciliations`. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_z_reports.amount`) for Store s02 (`store_id = 2`); flash snapshot value is $1,437.13.
- **Flash Void Count** = COUNT(`receipt_voids.void_id`) on reporting date; flash value is 0 (network total 286 void rows).
- **Average Ticket** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`); baseline is $10.65 across 2,273 tickets ($24,196.88 gross).
- **Tender Reconciliation Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.amount`); baseline tenders sum to $25,667.37 across 2,189 records.

## Status Code and Category Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released Z-report register balance (54 records for Store s02). | Yes |
| `VOID` | Cancelled line or order (`pos_voids_raw`: 253 rows, `receipt_voids`: 286 rows). | No |
| `REFUND` | Settled customer refund (`refunds`: 32 rows, gross $168.00). | Excluded |

## Reporting Caveats

- Store s02 operational data spans 2026-08-01 through 2026-08-18 across 2,273 tickets, 5,534 ticket items, and 54 Z-reports.
- Flash record for Store s02 ($1,437.13 net sales, 0 voids) belongs to an 8-store cohort totaling $9,230.98 in net sales and 0 voids.
- Reconciliations rely on 342 `register_reconciliations` and 342 `cash_drawer_counts` rows open through 2026-08-19.
- Itemized lines in `pos_s02_ticket_items` total $24,983.05 gross against ticket totals of $24,196.88 due to item-level modifier additions.