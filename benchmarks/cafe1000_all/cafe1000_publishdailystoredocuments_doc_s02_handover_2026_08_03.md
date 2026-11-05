# Store s02 Shift Handover Reference Note

Store s02 operational handover baseline through 2026-08-03 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Session Reconciliation | Daily balancing of `register_sessions` against `cash_drawer_counts` and `register_reconciliations` (54 network records). |
| Z-Report | Final register batch settlement stored in `pos_s02_z_reports` summarizing closed sessions. |
| Ticket Item | Line-level item sold in `pos_s02_ticket_items` attached to parent tickets. |
| Tender Settlement | Transaction settlement recorded in `pos_s02_tenders` for closed receipts. |

## 2. Operational Metrics

- **Average Ticket Value** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`pos_s02_tickets.id`). Store s02 baseline is $8.56 (255 tickets totaling $2,182.40).
- **Average Item Price** = SUM(`pos_s02_ticket_items.amount`) ÷ COUNT(`pos_s02_ticket_items.id`). Store s02 baseline is $4.26 (530 items totaling $2,256.50).
- **Average Tender Amount** = SUM(`pos_s02_tenders.amount`) ÷ COUNT(`pos_s02_tenders.id`). Store s02 baseline is $9.50 (246 tenders totaling $2,337.67).
- **Z-Report Average Gross** = SUM(`pos_z_reports.amount`) ÷ COUNT(`pos_z_reports.id`). Baseline is $424.30 across 31 network reports ($13,153.25 gross); Store s02 has 6 closed reports.

## 3. Staffing & Register Coverage

- Shift template windows begin at 05:30 with afternoon coverage scheduled through 13:00.
- Workforce coverage reflects 181 `shift_assignments` matching 181 `time_punches` and 181 `break_records`.
- Register hardware spans 18 active units across the store network with 54 total `register_sessions`.
- System sync monitoring shows 2 total incidents logged in `pos_sync_errors`.

## 4. Reporting Caveats

- `pos_s02_z_reports` cover 2026-08-01 through 2026-08-02; sessions for 2026-08-03 remain active until evening close.
- Ticket volume (255) does not equal tender volume (246); avoid 1:1 joins between `pos_s02_tickets` and `pos_s02_tenders`.
- Network voids comprise 26 rows in `pos_voids_raw` and 46 in `receipt_voids`; confirm line cancellations during drawer balancing.
- All store scheduling and time clock events strictly evaluate in `America/Los_Angeles` time.