# Store s07 Shift Handover Reference Note

Operational snapshot through 2026-08-04 15:30:00 (America/Los_Angeles). Store s07 cumulative POS records: 252 tickets ($2,298.63 gross), 554 ticket items ($2,373.00), 243 tenders ($2,470.91), and 6 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or closed drawer lifecycle in `register_sessions` (72 network-wide across 18 registers). |
| Midday Handover | Midday shift transfer between morning opening (05:30) and afternoon coverage (13:00 template). |
| Cash Reconciliation | Balance check logged in `register_reconciliations` paired with `cash_drawer_counts` (72 rows each). |
| Z-Report | Final end-of-day register closure record in `pos_s07_z_reports` (6 historical runs, 2026-08-01 to 2026-08-03). |

## 2. Bespoke Metric Formulas & Thresholds

- **Average Ticket Value** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`); s07 baseline is $9.12 ($2,298.63 across 252 tickets).
- **Item Price Average** = SUM(`pos_s07_ticket_items.amount`) ÷ COUNT(`pos_s07_ticket_items.item_id`); s07 baseline is $4.28 ($2,373.00 across 554 items).
- **Tender Collection Variance** = SUM(`pos_s07_tenders.tender_amount`) − SUM(`pos_s07_tickets.gross_amount`); reads $2,470.91 collected against $2,298.63 billed (+ $172.28 tip and fee variance).
- **Coverage Completion Rate** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); network operates at 240 punches against 240 scheduled assignments (1.00 ratio).

## 3. Register & Shift Encodings

| Stored value | Meaning | Counts as Active |
| --- | --- | --- |
| `05:30` | Opening morning shift start time in `shift_templates`. | Yes |
| `13:00` | Midday shift handover template mark in `shift_templates`. | Yes |
| `SYNC_ERR` | POS communication error in `pos_sync_errors` (2 system occurrences). | No |
| `Z_CLOSED` | Completed register batch in `pos_s07_z_reports` (6 batches closed). | No |

## 4. Reporting Caveats

- Midday handover reports generated before 15:30:00 on 2026-08-04 exclude final Z-reports, which post strictly after close (earliest 2026-08-01, latest closed batch 2026-08-03).
- Labor audit tables require joining `sched_time_clock` (181 rows) and `time_punches` (240 rows); punch counts reflect cross-system legacy pairings.
- Two sync errors exist in `pos_sync_errors` (2026-08-01 to 2026-08-03); verify tender parity before signing off register reconciliations.