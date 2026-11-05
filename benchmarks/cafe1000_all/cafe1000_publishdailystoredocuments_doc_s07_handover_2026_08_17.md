# Store s07 Shift Handover Reference Note

Midday shift handover context for Store s07 across 18 company registers and 306 register sessions recorded between 2026-08-01 and 2026-08-17 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Single shift drawer opening in `register_sessions` paired to `cash_drawer_counts` and `register_reconciliations` (306 rows each). |
| Handover Ticket | POS transaction processed at store terminal, tracked locally in `pos_s07_tickets` (1,340 rows). |
| Handover Tender | Finalized payment record in `pos_s07_tenders` (1,291 rows, gross $15,023.26). |
| Midday Line Count | Individual item sales recorded in `pos_s07_ticket_items` (3,230 rows, gross $14,545.50). |

## Bespoke Formulas & Operational Thresholds

- **Average Ticket Value (s07 POS)** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.id`). Stored ground truth is $10.55 per ticket ($14,135.61 gross across 1,340 tickets).
- **Average Tender Ratio** = SUM(`pos_s07_tenders.amount`) ÷ COUNT(`pos_s07_tenders.id`). Baseline stands at $11.64 across 1,291 tenders.
- **Item Price Average** = SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.id`). Midday average is $4.50.
- **Global Shift Cash Variance** = SUM(`int_cash_variances.amount`) across 162 shift logs; cumulative network variance reads -$15.00 (average -$0.09 per event).

## Register & Handover Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `Z_REPORT` | End-of-day/shift register settlement in `pos_s07_z_reports` (32 rows, 2026-08-01 to 2026-08-16). | Yes |
| `EXPORT_BATCH` | Batch POS sync extracted to data warehouse via `pos_export_batches` (128 total runs). | Yes |
| `RECONCILED` | Balanced drawer count matching actual vs expected cash in `register_reconciliations`. | Yes |
| `VOID` | Cancelled pre-tender transactions logged in `pos_voids_raw` (223 rows across chain). | No |

## Reporting Caveats

- `pos_s07_z_reports` cover up to 2026-08-16; midday transactions on 2026-08-17 remain in open `register_sessions` until evening close.
- Network-wide POS sync errors (`pos_sync_errors`) logged 8 failure events between 2026-08-01 and 2026-08-16.
- Staffing assignments in `shift_assignments` (1,044 records) run standard shifts starting between 05:30 and 13:00.
- All store timestamps evaluate under America/Los_Angeles timezone (`stores`, 26 records).