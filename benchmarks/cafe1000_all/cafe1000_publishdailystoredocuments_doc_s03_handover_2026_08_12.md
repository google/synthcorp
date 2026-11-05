# Store s03 Shift Handover & Register Operations Note

Simulation snapshot as of 2026-08-12 15:30:00. Store s03 midday operations baseline covers 892 tickets ($9,141.26 gross revenue) and 22 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | POS terminal shift tracking in `register_sessions` bounded by opening and closing drawer counts. |
| Midday Handover | Scheduled operational shift swap from opening (`05:30`) to midday/closing template (`13:00`). |
| Z-Report | Terminal-level EOD financial balancing extract stored in `pos_s03_z_reports` (22 runs logged). |
| Cash Reconciliation | Physical currency verification comparing counted cash against terminal totals in `register_reconciliations`. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Size** = SUM(`pos_s03_tickets.gross_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`); baseline benchmark is $10.25 (892 tickets).
- **Items Per Ticket** = COUNT(`pos_s03_ticket_items.ticket_item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`); Store s03 standard is 2.39 (2,135 items across 892 tickets).
- **Average Tender Amount** = SUM(`pos_s03_tenders.amount`) ÷ COUNT(`pos_s03_tenders.tender_id`); s03 baseline is $11.32 (855 tenders totaling $9,678.25).
- **Grinder Calibration Range** = `grinder_calibrations.setting_value`; acceptable dial-in limits must remain between 16.0 and 38.0.

## 3. Status Encodings

| Stored value | Meaning | Included in Revenue |
| --- | --- | --- |
| `COMPLETED` | Ticket finalized and settled via tender records | Yes |
| `VOID` | Cancelled receipt line or transaction before payment | No |
| `REFUND` | Post-sale settlement reversal (e.g. 24 network refunds) | No |
| `ZREL` | Reconciled register batch verified for end-of-day release | N/A |

## 4. Reporting Caveats

- `pos_s03_z_reports` records 22 closed batches through 2026-08-11; midday handover numbers for 2026-08-12 remain in open `register_sessions` until EOD Z-batch close.
- Shifts are governed by two fixed templates: morning opening at `05:30` and handover changeover at `13:00`.
- Ticket count (892 tickets, $9,141.26) differs from tender count (855 tenders, $9,678.25) due to split-tender consolidations and payment adjustments.
- Midday food safety audits in `view_food_safety_log_summary_2026_08_12` confirm exactly 4 sanitation and safety logs completed prior to 15:30:00.