# Store s06 Daily Sales Flash Reference

Operational revenue flash reporting rules, status encodings, and reconciliations for Store s06 and network stores.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS transaction status code indicating released net sales finalized at tender. |
| Sales Flash | Intra-day or preliminary daily aggregate of completed store transactions prior to GL reconciliation. |
| Void Count | Total count of voided line items or tickets registered during operational shifts. |
| Z-Report | End-of-shift register terminal reconciliation reading logged in `pos_s06_z_reports`. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_s06_ticket_items.amount`) for transactions with status `ZREL`; Store s06 reports $1,089.51 in the daily flash.
- **Total Void Count** = COUNT(`pos_voids_raw.id`) per store-day; Store s06 flash records exactly 0 voids.
- **Average Ticket POS** = SUM(`pos_s06_tickets.gross_revenue`) ÷ COUNT(`pos_s06_tickets.ticket_id`); Store s06 historical run-rate is $10.54 over 1,154 tickets.
- **Tender Reconciliation Total** = SUM(`pos_s06_tenders.amount`); Store s06 tracks $12,895.14 across 1,116 tender records.

## Status Encodings

| Stored Value | Meaning | Counts in Flash Net Sales |
| --- | --- | --- |
| `ZREL` | Released net sales transaction | Yes |
| `VOID` | Cancelled or zeroed line item | No |
| `REFUND` | Post-tender reversed transaction | No |
| `OPEN` | Active register session without Z-report | No |

## Reporting Caveats

- Store s06 daily flash reflects $1,089.51 net sales and 0 voids; network peer flash values range from $464.78 (Store 7) to $1,673.49 (Store 1).
- Cumulative Store s06 POS data spans 1,154 tickets ($12,164.92 gross) and 28 Z-reports from 2026-08-01 through 2026-08-14.
- Total system reconciliations across company registers stand at 270 rows in `register_reconciliations`.
- Shift records in `bb_tbl_shift` (252 rows) must match closed register sessions before final audit sign-off.