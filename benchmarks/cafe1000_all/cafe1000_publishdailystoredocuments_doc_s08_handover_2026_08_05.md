# Store s08 Shift Handover Reference

Operational state for Store s08 at midday handover as of 2026-08-05 15:30:00, covering activity from 2026-08-01 through 2026-08-05.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS terminal assignment tracked in `register_sessions`, balanced against `cash_drawer_counts`. |
| Z-Report | Final end-of-day register closure record stored in `pos_s08_z_reports` (8 completed reports). |
| Handover Window | Operational staffing turnover between the 05:30 open template and the 13:00 shift template. |
| Tender Record | Payment transaction logged in `pos_s08_tenders` (322 transactions totaling $3,241.21). |

## 2. Operational Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`); baseline is $9.17 across 334 tickets totaling $3,061.22.
- **Items Per Ticket** = COUNT(`pos_s08_ticket_items.line_item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`); Store s08 baseline is 2.22 (740 items across 334 tickets).
- **Tender Variance Rate** = (SUM(`pos_s08_tenders.amount`) − SUM(`pos_s08_tickets.gross_amount`)) ÷ SUM(`pos_s08_tickets.gross_amount`); reflects tips/over-tender ($3,241.21 vs $3,061.22).
- **Grinder Calibration Threshold** = `grinder_calibrations.setting_value` must be kept between 18.0 and 38.0 across daily quality checks.

## 3. Status and Session Encodings

| Stored Value | Meaning | Counts Toward Daily Sales |
| --- | --- | --- |
| `OPEN` | Active midday session in `register_sessions` accepting receipts. | Yes |
| `CLOSED` | Balanced session finalized in `register_reconciliations`. | Yes |
| `Z_FINAL` | Closed daypart state recorded in `pos_s08_z_reports`. | Yes |
| `VOID` | Cancelled line or order in `pos_voids_raw` or `receipt_voids`. | No |

## 4. Reporting Caveats

- `pos_s08_z_reports` only contains batches through 2026-08-04 (8 rows); 2026-08-05 intraday shift sales must be queried directly from `register_sessions` and `pos_s08_tickets`.
- Handover labor reconciliation must map punches between opening (05:30) and afternoon (13:00) templates using `sched_time_clock` (240 company-wide rows).
- Total ticket gross ($3,061.22) is lower than raw item gross ($3,170.00 across 740 lines) due to line discounts applied before tender.
- Midday tip pooling is not finalized until end-of-day register closure; `tip_pools` records do not reflect unclosed 2026-08-05 sessions.