# Store s07 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS Z-report released net sales finalized after register close. |
| Sales Flash | Daily provisional sales reporting aggregated across active store registers. |
| Void Count | Total voided transaction records logged in `pos_voids_raw` or POS tickets. |
| Reconciliation | Balancing drawer and tenders against `pos_s07_z_reports` totals. |

## 2. Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) from POS Z-reports where status is released; Store 7 flash value is $1,167.92 (network store range: $881.29 to $1,568.35).
- **Daily Void Count** = COUNT(`void_id`) from POS terminal logs; tolerance threshold is 0 per flash reporting cycle (Store 7 flash count is 0).
- **Average Ticket Amount** = SUM(`pos_s07_tickets.amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`); cumulative store average is $11.23 across 1,933 tickets ($21,705.62 total).
- **Item Average Ticket** = SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.item_id`); cumulative item average is $4.55 across 4,909 items ($22,327.50 total).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Z-report reconciled and released daily revenue. | Yes |
| `COMPLETED` | Fully tendered ticket in `pos_s07_tickets`. | Yes |
| `VOID` | Cancelled pre-tender or line reversal in `pos_voids_raw`. | No |
| `REFUND` | Post-tender reversal in `refunds` (48 records in database). | No |

## 4. Reporting Caveats

- Store 7 reported 0 voids and $1,167.92 ZREL sales for the flash period; network total voids across all 8 flash stores remained 0.
- Store 7 cumulative tenders in `pos_s07_tenders` total 1,863 records ($23,095.32), which exceeds ticket gross ($21,705.62) due to tips and split tenders.
- Flash reporting relies on `pos_s07_z_reports` (46 sessions spanning 2026-08-01 through 2026-08-23); dates outside this window require warehouse backfill staging.