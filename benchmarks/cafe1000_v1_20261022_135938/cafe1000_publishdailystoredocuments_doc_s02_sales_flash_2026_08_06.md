# Store s02 Daily Sales Flash & Z-Report Reconciliation

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report sales release extracted from closed register sessions and reconciled against tenders. |
| Daily Sales Flash | Daily snapshot reporting net sales and void counts across company-operated stores 1 through 8. |
| Void Count | Sum of post-tender void events recorded in `receipt_voids` and `pos_voids_raw` per store. |
| Register Reconciliation | End-of-shift balancing record matching cash drawers to `pos_z_reports` totals. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_s02_ticket_items.amount`) minus item discounts for closed batches; flash benchmark for Store 2 is $1,048.90 (store range across stores 1–8 runs from $582.89 to $1,327.84).
- **Void Count** = COUNT(`pos_voids_raw.ticket_id`) per store date partition; flash snapshot threshold is 0 for Store 2.
- **Average Ticket Baseline** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`); evaluates to $8.75 across 617 tickets ($5,395.98 total gross).
- **Tender Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.amount`); cumulative Store 2 variance evaluates between $5,720.53 (595 tenders) and $5,395.98 (617 tickets).

## Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Reconciled register end-of-day release (15 records in `pos_s02_z_reports`). | Yes |
| `VOID` | Cancelled transaction; 0 in Store 2 flash, 70 system rows in `pos_voids_raw`. | No |
| `CLOSED` | Terminal shift finished; 108 global records in `register_reconciliations`. | Yes |
| `SYNC_ERR` | POS data transmission discrepancy; 2 system rows in `pos_sync_errors`. | No |

## Reporting Caveats

- Flash reporting for Store 2 tracks $1,048.90 net sales and 0 voids, representing a single daily slice rather than cumulative store history (617 tickets, $5,395.98).
- Store 2 tender records (595 rows, $5,720.53) do not match ticket count (617 rows) due to uncommitted sessions or split payment structures.
- POS Z-reports for Store 2 cover only 2026-08-01 through 2026-08-05 across 15 reports; flash tables continue through 2026-08-06.
- Daily flash summaries (`view_daily_sales_flash_summary_*`) maintain exactly 8 active store rows per day.