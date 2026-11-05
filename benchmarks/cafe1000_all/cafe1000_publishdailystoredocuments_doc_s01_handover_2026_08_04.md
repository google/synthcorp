# Store s01 Shift Handover Reference Note

Store s01 midday operational summary as of simulation timestamp 2026-08-04 15:30:00 (America/Los_Angeles). Covers 389 tickets, 888 ticket items, 376 tenders, and 9 historical Z-reports (2026-08-01 to 2026-08-03).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or closed POS terminal work period logged in `register_sessions`. |
| Cash Reconcile | Comparison between `cash_drawer_counts` and tracked system sales in `register_reconciliations`. |
| Midday Handover | Shift transitional checkpoint covering morning opening (05:30) through midday handover (13:00). |
| Tender Record | A tender payment transaction row captured in `pos_s01_tenders`. |

## 2. Bespoke Metric Formulas & Operational Thresholds

- **Store s01 Gross Ticket Revenue** = SUM(`pos_s01_tickets.total_amount`), totaling $3,714.03 across 389 tickets (average ticket $9.55).
- **Store s01 Tender Realization** = SUM(`pos_s01_tenders.amount`), totaling $3,942.35 across 376 tenders (average tender $10.48).
- **Store s01 Item Yield** = SUM(`pos_s01_ticket_items.price`), totaling $3,819.00 across 888 items (average $4.30 per item).
- **Grinder Calibration Threshold** = Calibration setting tracked in `grinder_calibrations`; valid operating bounds are 18.0 to 38.0.

## 3. Register & Shift Encodings

| Stored Value | Meaning | Counts Toward Daily POS Sales |
| --- | --- | --- |
| `05:30` | Opening morning shift start in `shift_templates`. | Yes |
| `13:00` | Midday shift handover timestamp in `shift_templates`. | Yes |
| `pos_s01_z_reports` | End-of-day register closing report; 9 recorded (2026-08-01 to 2026-08-03). | No (reporting artifact) |
| `pos_sync_errors` | Register synchronization failure event; 2 system-wide rows logged. | No |

## 4. Reporting Caveats

- `pos_s01_z_reports` only contains finalized entries through 2026-08-03; intraday 2026-08-04 sessions remain unclosed.
- Total POS tenders ($3,942.35) exceed gross tickets ($3,714.03) due to tip allocations and tender surcharges.
- Time tracking spans 240 `time_punches` and 240 `break_records` network-wide, but store-level schedules rely on standard shifts starting at 05:30 and 13:00.
- POS terminal configurations are fixed at 18 terminals across the chain; Store s01 data extracts map specifically to `pos_s01_*` tables.