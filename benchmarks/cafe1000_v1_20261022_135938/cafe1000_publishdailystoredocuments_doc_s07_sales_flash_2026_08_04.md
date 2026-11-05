# Store s07 Daily Sales Flash Reference

Daily sales flash metrics covering store `s07` (store_id 7) across POS operations, reconciliations, and network-wide benchmarks through 2026-08-04 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | End-of-day register net revenue flash figure extracted from POS Z-reports. |
| Total Void Count | Count of voided line items or transactions posted in `pos_voids_raw` or POS terminal logs. |
| Register Session | Shift-level register operating period tracked in `register_sessions` (72 system rows). |
| Daily Sales Flash | Daily summary snapshot aggregated across stores 1 through 8. |

## 2. Bespoke Metric Formulas and Targets

- **Store s07 Net Sales**: Flash value reads $801.35 from store benchmark data; ticket item gross total in `pos_s07_ticket_items` equals $2,373.00 across 554 records.
- **Store s07 Void Count**: Reads exactly 0 voids in the daily sales flash reporting snapshot.
- **Average Ticket Value (s07)**: SUM(`pos_s07_tickets.amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`) = $9.12 (total $2,298.63 over 252 tickets).
- **Tender Collection (s07)**: SUM(`pos_s07_tenders.amount`) across 243 tenders equals $2,470.91, averaging $10.17 per tender.

## 3. Flash Sales Summary & Status Encodings

| Store ID | Stored Value Code | ZREL Net Sales | Void Count | Included in Flash |
| --- | --- | --- | --- | --- |
| 1 | `s01` | $1,079.17 | 0 | Yes |
| 2 | `s02` | $1,013.13 | 0 | Yes |
| 3 | `s03` | $548.83 | 0 | Yes |
| 4 | `s04` | $757.80 | 0 | Yes |
| 5 | `s05` | $827.38 | 0 | Yes |
| 6 | `s06` | $821.73 | 0 | Yes |
| 7 | `s07` | $801.35 | 0 | Yes |
| 8 | `s08` | $681.91 | 0 | Yes |

## 4. Reporting Caveats

- `pos_s07_z_reports` contains 6 Z-report records covering 2026-08-01 through 2026-08-03; current-day flash values reflect unfinalized register sessions.
- Network-wide raw void table `pos_voids_raw` holds 41 rows, but store-specific daily flash report records 0 voids for all stores 1–8.
- Register reconciliations (`register_reconciliations`) have 72 rows system-wide, matching the 72 recorded `cash_drawer_counts`.
- Time punches and shifts are stored in America/Los_Angeles timezone.