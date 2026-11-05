# Store Daily Sales Flash & Reconciliation Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS register reading released at register session close from `pos_z_reports` and `register_reconciliations`. |
| Daily Sales Flash | Fast-polling net sales and void rollup generated per store prior to end-of-day bank reconciliation. |
| Void Count | Tally of cancelled transactions logged in `pos_voids_raw` or `receipt_voids`. |
| Tender Reconciliation | Variance check between `pos_s01_tenders` and drawer counts across 90 `register_sessions`. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_s01_tickets.gross_amount`) minus item voids/refunds in closed Z-reports; Store 1 records $1,206.95 in the daily flash.
- **Flash Void Count** = COUNT(`receipt_voids.receipt_id`); equals 0 across stores 1 through 8 in the flash snapshot despite 75 system-wide rows.
- **Average Ticket Value** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`ticket_id`); Store 1 averages $9.44 across 510 tickets ($4,813.82 total).
- **Tender-to-Sales Variance** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_tickets.amount`); Store 1 gross tender volume is $5,113.26 across 494 tenders.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Register release status for closed Z-report daily revenue batch. | Yes |
| `VOID` | Cancelled order line or whole ticket in `pos_voids_raw` (55 rows total). | No |
| `REFUND` | Settled line reversal recorded in `refunds` (8 rows, $24.00 gross). | No |
| `OPEN` | Active unclosed register session in `register_sessions`. | No |

## Reporting Caveats

- Flash reporting views (`view_daily_sales_flash_summary_2026_08_01` to `08_05`) partition exactly 8 corporate stores per calendar day.
- Store 1 totals 12 rows in `pos_s01_z_reports` spanning 2026-08-01 through 2026-08-04; post-flash reconciliations must align to this 4-day window.
- Unresolved data transmission errors (`pos_sync_errors`, 2 rows) require auditing before locking `register_reconciliations` (90 rows).
- Catering orders (1 record, $187.50 on 2026-08-03) and DoorDash/UberEats integrations post via external feeds and bypass register ZREL flash lines.