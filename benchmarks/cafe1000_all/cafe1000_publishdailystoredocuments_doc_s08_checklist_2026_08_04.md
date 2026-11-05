# Store s08 Operational Checklist and Register Settlement Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement report generated per terminal session (`pos_s08_z_reports`). |
| Drawer Count | Physical cash audit logged in `cash_drawer_counts` against expected register balance. |
| Sanitation Check | Food safety and sanitization inspection logged per daypart in `sanitation_checks`. |
| Opening Shift | Earliest scheduled store preparation shift starting at 05:30 per `shift_templates`. |

## Metric Formulas and Operational Thresholds

- **Settlement Variance** = `cash_drawer_counts.counted_amount` − `cash_drawer_counts.expected_amount`. Threshold is ±$0.00; non-zero variance requires manager sign-off.
- **Store s08 Average Ticket** = SUM(`pos_s08_tickets.total_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Baseline is $9.35 over 254 tickets ($2,374.59 gross).
- **Tender Realization Rate** = SUM(`pos_s08_tenders.amount`) ÷ SUM(`pos_s08_tickets.total_amount`). Baseline is 105.34% ($2,501.30 tenders across 245 payments due to tips/over-tenders).
- **Item Intensity** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`). Baseline is 2.26 items/ticket (575 items, $2,446.75 gross).

## Settlement and Inspection Encodings

| Stored value | Meaning | Settled / Valid |
| --- | --- | --- |
| `BALANCED` | Drawer count matches system expected cash | Yes |
| `OUT_OF_BALANCE` | Variance detected between drawer count and tenders | Yes |
| `PASS` | Sanitation checklist or temperature log meets hygiene spec | Yes |
| `FAIL` | Sanitation failure or temperature excursion flagged | No |

## Reporting Caveats

- `pos_s08_z_reports` contains 6 completed records covering 2026-08-01 through 2026-08-03; 2026-08-04 closing Z-reports are pending evening register close after simulation time 15:30:00.
- `pos_s08_tenders` ($2,501.30 across 245 records) exceeds ticket totals ($2,374.59 across 254 tickets) because customer tips and split payments post to tender amounts.
- Total chain `sanitation_checks` equals 64 rows and `temperature_readings` equals 256 rows across all 8 operating locations through 2026-08-04.
- Opening checklists must be finalized prior to 06:00 open; earliest shift assignments clock in at 05:30.