# Store s04 Shift Handover Reference Note

Store s04 operational handover through 2026-08-16 15:30:00. Cumulative POS history: 1,265 tickets ($13,427.47), 3,084 items ($13,818.30), 1,203 tenders ($14,182.59), and 30 Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Drawer assignment tracked from open to reconciliation in `register_sessions`. |
| Z-Report | Final end-of-day register settlement record in `pos_s04_z_reports`. |
| Midday Handover | Operational shift change scheduled at 13:00 between morning and afternoon teams. |
| Drawer Variance | Net difference between actual cash counted and expected drawer balance in `cash_drawer_counts`. |

## Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s04_tickets.total_amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Store s04 operational baseline is $10.61.
- **Item Attach Rate** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Store s04 baseline is 2.44 items per ticket (3,084 items / 1,265 tickets).
- **Average Tender Amount** = SUM(`pos_s04_tenders.amount`) ÷ COUNT(`pos_s04_tenders.tender_id`). Baseline is $11.79 across 1,203 tenders ($14,182.59 total).
- **Drawer Discrepancy Threshold** = ABS(`cash_drawer_counts.cash_counted` − `register_reconciliations.expected_amount`). Any variance > $5.00 requires a shift audit note.

## Register & Session Status Encodings

| Stored value | Meaning | Counts toward shift totals |
| --- | --- | --- |
| `OPEN` | Drawer actively in service during shift. | Yes |
| `CLOSED` | Drawer closed at midday or close; pending final count. | Yes |
| `RECONCILED` | Balanced against tender totals in `register_reconciliations`. | Yes |
| `SUSPENDED` | Temporarily offline; no orders permitted. | No |

## Reporting Caveats

- `pos_s04_z_reports` contains 30 closed records strictly covering 2026-08-01 through 2026-08-15 (exactly two sessions per day).
- Live 2026-08-16 midday session transactions do not appear in `pos_s04_z_reports` until end-of-day posting.
- Gross tender sum ($14,182.59) exceeds gross ticket revenue ($13,427.47) due to tip capture across `pos_s04_tenders`.
- Morning shift coverage follows `shift_templates` running 05:30 to 13:00; hours beyond 13:00 must be joined to afternoon punches in `time_punches`.