# Store s07 Shift Handover Reference Note

Operational status at 2026-08-08 15:30:00 for Store s07: 583 tickets, 1,266 ticket items, 564 tenders, and 14 Z-reports spanning 2026-08-01 through 2026-08-07.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous physical terminal shift recorded in `register_sessions`. |
| Z-Report | Formal end-of-day register reconciliation row in `pos_s07_z_reports`. |
| Midday Handover | Operational cut between morning shift (template start 05:30) and afternoon shift (template start 13:00). |
| Tender Record | Settled payment transaction row stored in `pos_s07_tenders`. |

## Metric Formulas and Thresholds

- **Average Ticket Value** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets`; store baseline is $9.08 across 583 tickets ($5,296.53 total).
- **Average Item Price** = SUM(`item_amount`) ÷ COUNT(`item_id`) from `pos_s07_ticket_items`; baseline is $4.32 across 1,266 lines ($5,463.25 total).
- **Tender Coverage Ratio** = COUNT(`tender_id`) in `pos_s07_tenders` ÷ COUNT(`ticket_id`) in `pos_s07_tickets`; benchmark is 0.967 (564 tenders vs 583 tickets).
- **Tender-Ticket Net Delta** = SUM(`tender_amount`) from `pos_s07_tenders` − SUM(`gross_amount`) from `pos_s07_tickets`; current balance is +$387.78 ($5,684.31 vs $5,296.53).

## Status Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `CLOSED` | Fully balanced register session post Z-report | Yes |
| `OPEN` | Live midday register session active on POS | Yes |
| `SYNC_ERROR` | Terminal sync failure in `pos_sync_errors` (2 enterprise rows) | No |
| `ZREL` | Zero-balance release loyalty audit state | No |

## Reporting Caveats

- `pos_s07_z_reports` contains 14 completed closures through 2026-08-07; active transactions for 2026-08-08 remain unbatched until night close.
- Staffing transitions cross from the 05:30 shift template to the 13:00 shift template; coverage remains live at the 15:30:00 simulation point.
- Total tender value ($5,684.31) exceeds ticket gross ($5,296.53) because tips and over-tenders post directly to `pos_s07_tenders`.
- Two recorded system exceptions in `pos_sync_errors` require checking terminal local storage before querying centralized extracts.