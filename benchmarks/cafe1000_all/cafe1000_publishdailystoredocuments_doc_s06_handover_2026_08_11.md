# Store s06 Shift Handover Reference

Operational state for Store s06 through simulation timestamp 2026-08-11 15:30:00 (America/Los_Angeles). Pos tickets logged: 812 ($8,076.33 gross), 1,886 ticket items ($8,337.80 gross), and 786 tenders ($8,571.20 gross).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift transition occurring between morning open (`05:30`) and afternoon close (`13:00` template changeover). |
| Register Session | Continuous open drawer logged in `register_sessions`, balanced via `cash_drawer_counts` and `register_reconciliations`. |
| Z-Report | End-of-day register closure record in `pos_s06_z_reports`; 20 reports logged through 2026-08-10. |
| Cash Variance | Discrepancy between calculated tender totals and physically counted cash in `int_cash_variances`. |

## 2. Bespoke Metrics & Formulas

- **Cash Variance** = `counted_amount` − `expected_amount` from `int_cash_variances`; network-level net variance runs at -$20.00 across 54 audit rows (average -$0.37).
- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s06_tickets`; store benchmark sits at $9.95 across 812 tickets.
- **Tender Coverage Ratio** = COUNT(`tender_id`) ÷ COUNT(`ticket_id`) comparing `pos_s06_tenders` (786 rows) to `pos_s06_tickets` (812 rows).
- **Shift Break Compliance** = COUNT(`break_id`) ÷ COUNT(`punch_id`) joining `break_records` to `time_punches` (663 rows each across the active roster).

## 3. Register & Shift Status Encodings

| Stored Value | Meaning | Affects Reconciliation |
| --- | --- | --- |
| `OPEN` | Active register session accepting POS transactions. | No |
| `RECONCILED` | Balanced drawer count matching `register_reconciliations`. | Yes |
| `SYNC_ERROR` | Terminal communication fault recorded in `pos_sync_errors` (3 events total). | Yes |
| `VOID` | Voided line item logged in `pos_voids_raw` (146 total). | No |

## 4. Reporting Caveats

- Store s06 Z-reports in `pos_s06_z_reports` cover 2026-08-01 through 2026-08-10; current midday trading for 2026-08-11 is open and unfinalized.
- Tenders ($8,571.20) exceed ticket face value ($8,076.33) due to over-tendering and tip disbursements tracked in `tip_pools`.
- Timecard punches across `time_punches` and `shift_assignments` track exactly 1:1 (663 records); do not use outer joins for labor hours.