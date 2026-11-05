# Store s07 Shift Handover Reference Note

Operational window 2026-08-01 to 2026-08-08 (as of 2026-08-09 15:30:00 America/Los_Angeles). Store s07 logged 666 tickets ($6,343.41 gross), 1,502 ticket items ($6,538.10), 645 tenders ($6,811.52), and 16 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS assignment tracked in `register_sessions` and balanced via `cash_drawer_counts`. |
| Z-Report | End-of-shift register closing record stored in `pos_s07_z_reports` (2 daily sessions per register). |
| Shift Assignment | Scheduled employee coverage logged in `shift_assignments` against templates `05:30` and `13:00`. |
| Tender Discrepancy | Variance between physical drawer drops and gross recorded receipts in `int_cash_variances`. |

## 2. Bespoke Metric Formulas and Operational Thresholds

- **Average Ticket Value** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`); store s07 benchmark is $9.52.
- **Item Attach Rate** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`); historical baseline is 2.26 items/ticket (1,502 items across 666 tickets).
- **Tender Coverage Ratio** = SUM(`pos_s07_tenders.amount`) ÷ SUM(`pos_s07_tickets.gross_amount`); store s07 baseline is 1.074 ($6,811.52 tenders vs $6,343.41 tickets).
- **Midday Labor Pacing** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.shift_id`); shifts crossing the 13:00 handover require a 100% punch match.

## 3. Status and Register Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `Z_CLOSED` | Session closed with completed Z-report (16 store s07 records) | Yes |
| `DRAWER_BALANCED` | Cash drawer reconciled in `register_reconciliations` with variance = 0 | Yes |
| `ACTIVE_REG` | POS terminal actively processing orders during midday window | Yes |
| `OFFLINE` | Standby or offline terminal config in `pos_terminal_configs` | No |

## 4. Reporting Caveats

- Store s07 raw registers run on 2 Z-reports per calendar day; counting `pos_s07_z_reports` yields exactly 16 shift closures across the 8-day operational window.
- Tender sum ($6,811.52) exceeds ticket gross total ($6,343.41) due to tips and card processing adjustments captured in tender tenders table (`pos_s07_tenders`).
- Do not query live simulation day 2026-08-09 for closed shift reconciliations; Z-reports for store s07 cut off on 2026-08-08.
- Shift assignments switch at template boundary 13:00; time clock intervals spanning morning and afternoon must be split using `sched_time_clock`.