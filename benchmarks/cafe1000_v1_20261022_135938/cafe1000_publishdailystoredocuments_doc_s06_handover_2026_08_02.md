# Store s06 Shift Handover Reference Note

Simulation state as of 2026-08-02 15:30:00 (America/Los_Angeles) covering Store s06 register sessions, drawer reconciliations, staffing coverage, and midday audit logs.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS operating period tracked in `register_sessions` and tied to terminal configs. |
| Z-Report | Finalized register balance summary stored in `pos_s06_z_reports` closing a drawer sequence. |
| Time Punch | Clock event recorded in `time_punches` (matched to scheduled shifts in `shift_assignments`). |
| Food Safety Summary | Midday sanitation check logged via `view_food_safety_log_summary_2026_08_02`. |

## 2. Bespoke Metrics & Thresholds

- **Gross POS Sales** = SUM(`pos_s06_tickets.gross_amount`); Store s06 volume totals 75 tickets at $696.74 (average ticket $9.29).
- **Tender Balance Total** = SUM(`pos_s06_tenders.amount`); Store s06 tenders sum to $730.18 across 71 tender records (average $10.28).
- **Basket Line Intensity** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`); Store s06 achieved 2.24 items/ticket (168 items, $725.00 gross, $4.32 average).
- **Grinder Calibration Range** = Setting in `grinder_calibrations.setting_value`; acceptable calibration window is 18.0 to 35.0.

## 3. Session & Status Encodings

| Stored value | Meaning | Counts toward reporting |
| --- | --- | --- |
| `pos_s06_z_reports` | Reconciled register batch (2 records logged for Store s06). | Yes |
| `pos_sync_errors` | POS terminal sync failure flag (1 system record present). | No |
| `05:30` | Shift template opening start time (`shift_templates`). | Yes |
| `13:00` | Shift template midday handover start time (`shift_templates`). | Yes |

## 4. Reporting Caveats

- Store s06 has 2 historical `pos_s06_z_reports` covering 2026-08-01; midday sessions on 2026-08-02 remain open until EOD close.
- Exactly 1 record exists in `pos_sync_errors`; reconcile offline tickets before finalizing register variances.
- Midday safety compliance displays 1 record in `view_food_safety_log_summary_2026_08_02` versus 2 records on 2026-08-01.
- All store operations operate strictly within timezone `America/Los_Angeles`.