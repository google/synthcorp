# Store s04: Shift Handover & Midday Operational Reference

Operational context: Store s04 daily handover tracking through 2026-08-06 15:30:00 across register sessions, POS ticket operations, and labor coverage.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS session in `register_sessions` tied to physical equipment, closed via Z-report. |
| Z-Report | Final register settlement in `pos_s04_z_reports` (10 rows recorded through 2026-08-05). |
| Cash Drawer Count | Cash audit record in `cash_drawer_counts` reconciling physical cash against tender totals. |
| Midday Handover | Operational checkpoint executed at shift transition (shift templates span 05:30 to 13:00). |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s04_tickets.total`) ÷ COUNT(`pos_s04_tickets.id`). Actual s04 baseline: $9.89 ($4,046.97 gross across 409 tickets).
- **Item Multi-Pack Depth** = COUNT(`pos_s04_ticket_items.id`) ÷ COUNT(`pos_s04_tickets.id`). Actual s04 baseline: 2.35 items/ticket (961 items across 409 tickets; $4,162.25 gross).
- **Tender Realization Rate** = SUM(`pos_s04_tenders.amount`) ÷ SUM(`pos_s04_tickets.total`). Actual: 1.052 ($4,258.14 collected across 384 tenders vs $4,046.97 ticket gross).
- **Incident Threshold** = Flag shift when system-wide `incident_reports` > 0 (store network total: 9 incidents across 20 stores).

## 3. Register & Shift Encodings

| Stored Value | Meaning | Counts Toward Daily Sales |
| --- | --- | --- |
| `pos_s04_tickets` | Store s04 POS transaction (409 records, $4,046.97) | Yes |
| `pos_s04_ticket_items` | Individual line sales (961 records, $4,162.25) | Yes |
| `pos_s04_tenders` | Tender settlement lines (384 records, $4,258.14) | No (Payment only) |
| `pos_s04_z_reports` | Register session reconciliations (10 records) | No (Control total) |

## 4. Reporting Caveats

- `pos_s04_z_reports` covers completed sessions through 2026-08-05 (10 records); midday shifts on 2026-08-06 remain open until final close.
- Network-wide register counts reflect 18 total terminals across 20 stores, with 108 total `register_sessions` and 108 `register_reconciliations` logged.
- Void adjustments (`pos_voids_raw`: 70 rows system-wide; `receipt_voids`: 90 rows) must be excluded before matching tender summaries.
- Store s04 operates under `America/Los_Angeles` timezone alignment; all time punches (360 total network rows) reflect local scheduling.