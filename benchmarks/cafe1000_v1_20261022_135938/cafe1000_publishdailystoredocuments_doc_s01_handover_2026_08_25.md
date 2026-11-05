# Store s01 Shift Handover Reference

Operational state for Store s01 at simulation timestamp 2026-08-25 15:30:00 (timezone: America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS drawer period mapped to `register_sessions` (456 total rows across network). |
| Z-Report | Closed register summary report; Store s01 tracks 72 runs in `pos_s01_z_reports` through 2026-08-24. |
| Midday Handover | Transition between morning shift template (`05:30`) and afternoon template (`13:00`). |
| Drawer Reconciliation | Audit matching physical drawer count against tenders in `register_reconciliations` (450 total rows). |

## 2. Bespoke Metric Formulas & Thresholds

- **Average Ticket Amount** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s01_tickets` (Store s01 baseline: $11.45 across 3,101 tickets, grossing $35,494.90).
- **Average Item Price** = SUM(`line_amount`) ÷ COUNT(`item_id`) from `pos_s01_ticket_items` (Store s01 baseline: $4.54 across 8,051 items, grossing $36,530.20).
- **Tender Realization Rate** = SUM(`amount`) in `pos_s01_tenders` ÷ COUNT(`tender_id`) (Store s01 baseline: $12.57 average across 3,010 tenders, grossing $37,822.15).
- **Staffing Coverage Adherence** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`) (Target: 1.00; systemwide count stands at 1,527 punches for 1,527 assignments).

## 3. Status Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `OPEN` | Active register session currently accepting customer tickets. | Yes |
| `CLOSED` | Completed register session awaiting final reconciliation count. | Yes |
| `ZREL` | Reconciled register session tied to terminal Z-report. | Yes |
| `VOID` | Cancelled line or ticket, recorded in `pos_voids_raw` (334 total records). | No |

## 4. Reporting Caveats

- `pos_s01_z_reports` covers closed business days from 2026-08-01 to 2026-08-24; the 2026-08-25 midday drawer remains unposted until end-of-day reconciliation.
- Staffing shifts span opening template `05:30` to midday handover `13:00`; midday punches align with 1,527 completed shift assignments.
- Midday operational checks on 2026-08-25 contain 3 logged logs in `view_food_safety_log_summary_2026_08_25`.
- Do not combine Store s01 POS exports (`pos_s01_tickets`) directly with back-office staging (`stg_pos_tickets`) without filtering for the 2026-08-25 run.