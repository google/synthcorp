# Store s04 Shift Handover Reference

Operational state for Store s04 as of 2026-08-28 15:30:00 across 2,242 tickets, 2,147 tenders, and 54 recorded Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS daily reconciliation summary stored in `pos_s04_z_reports` (54 runs through 2026-08-27). |
| Register Session | Active terminal period tracked in `register_sessions` (510 network records). |
| Tender Discrepancy | Variance between recorded tender settlement (`pos_s04_tenders`) and cash drawer counts. |
| Midday Handover | Operational shift exchange executed between opening (05:30) and midday (13:00) templates. |

## 2. Metrics

- **Average Ticket Value** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s04_tickets`; baseline is $11.64 ($26,094.90 total across 2,242 tickets).
- **Line Attach Rate** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) using `pos_s04_ticket_items` and `pos_s04_tickets`; Store s04 baseline is 2.64 items/ticket (5,910 items).
- **Average Tender Amount** = SUM(`tender_amount`) ÷ COUNT(`tender_id`) from `pos_s04_tenders`; benchmark is $12.85 ($27,595.14 across 2,147 records).
- **Grinder Calibration Threshold** = Target grind setting in `grinder_calibrations`; must remain between 15.0 and 38.0.

## 3. Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `OPEN` | Live terminal drawer active in `register_sessions` | Yes |
| `RECONCILED` | Completed count matching `register_reconciliations` (504 network rows) | Yes |
| `Z_CLOSED` | Session closed and batched via `pos_s04_z_reports` | Yes |
| `SYNC_ERROR` | Terminal failure logged in `pos_sync_errors` (13 system records) | No |

## 4. Reporting Caveats

- Historical store records in `pos_s04_tickets` cover 2026-08-01 through 2026-08-27; transactions on 2026-08-28 prior to 15:30:00 remain unclosed until final Z-report generation.
- Recorded tenders ($27,595.14) exceed gross ticket totals ($26,094.90) due to tips and over-tendering reconciliations.
- Shift scheduling utilizes 9 store shift templates starting at 05:30 with relief handovers starting at 13:00.
- Drawer reconciliations must balance against the 504 network baseline entries in `cash_drawer_counts`.