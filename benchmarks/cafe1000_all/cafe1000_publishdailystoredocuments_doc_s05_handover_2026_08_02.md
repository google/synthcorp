# Store s05 Shift Handover Note

Midday shift handover reference for Store s05 as of 2026-08-02 15:30:00 simulation timestamp.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Session | One `register_sessions` lifecycle row tied to a physical terminal in `registers`. |
| POS Raw Ticket | Stored line in `pos_s05_tickets`; staging row for store register events. |
| Z-Report | Final register end-of-day reconciliation row in `pos_s05_z_reports`. |
| Daypart Shift | Opening template starting at `05:30` through midday handover at `13:00`. |

## 2. Bespoke Metrics & Thresholds

- **Store s05 Gross Revenue** = SUM(`pos_s05_tickets.gross_amount`); reads $900.79 across 102 tickets (avg ticket $8.83).
- **POS Tender Capture Rate** = SUM(`pos_s05_tenders.amount`) ÷ SUM(`pos_s05_tickets.gross_amount`); reads $918.95 across 94 tenders.
- **Item-to-Ticket Multiplier** = COUNT(`pos_s05_ticket_items.item_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`); reads 223 items across 102 tickets ($929.50 line gross; 2.19 items/ticket).
- **Grinder Calibration Threshold** = Evaluated against `grinder_calibrations`; must remain between `18.0` and `35.0` dial range.

## 3. Register & Entity Encodings

| Stored Value | Meaning | Counts in Sales Handover |
| --- | --- | --- |
| `pos_s05_tickets` | Raw store register ticket records (102 rows). | Yes |
| `pos_s05_tenders` | Register tender receipts (94 rows, $918.95). | Yes |
| `pos_s05_z_reports` | Daily terminal closure balance (2 rows, 2026-08-01). | Yes (prior close) |
| `refunds` | Register customer returns (0 rows systemwide). | No |
| `receipt_voids` | Global receipt void events (31 rows total). | No |

## 4. Operational Handover Caveats

- Store s05 has 2 completed `pos_s05_z_reports` for 2026-08-01; 2026-08-02 midday sessions remain open and unreconciled.
- Shift assignments across staff follow `shift_templates` spanning `05:30` to `13:00` for morning coverage; 70 active time records exist in `sched_time_clock`.
- Zero store-specific refunds (`refunds` has 0 rows); voids must be checked against raw table entries (`receipt_voids` total is 31).
- Timezone reporting for store operations operates strictly in `America/Los_Angeles`.