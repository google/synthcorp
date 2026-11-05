# Store s03 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation verification for store s03 (operational window 2026-08-01 to 2026-08-17).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register closure record in `pos_s03_z_reports`; 32 total reports logged across 16 days. |
| Drawer Reconciliation | Variance check comparing counted tender against expected totals in `register_reconciliations`. |
| Sanitation Check | Routine operational safety review recorded in `sanitation_checks` (272 network records). |
| Grinder Calibration | Opening dial-in verification stored in `grinder_calibrations`; measures shot runtime (15.0s to 38.0s). |

## 2. Bespoke Metrics & Thresholds

- **Register Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; tracked via `int_cash_variances` (network aggregate: -$15.00 across 162 records).
- **Settled Revenue** = SUM(`amount`) from `pos_s03_tenders`; store s03 gross settlement totals $14,542.28 across 1,243 records.
- **Ticket Item Average** = SUM(`pos_s03_ticket_items.amount`) ÷ COUNT(`pos_s03_ticket_items.item_id`); s03 benchmark is $4.48 across 3,147 items.
- **Dial-in Runtime Window** = `grinder_calibrations.shot_seconds`; acceptable operational extraction bounds are 15.0 to 38.0 seconds.

## 3. Register & Checklist Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `CLOSED` | Shift ended, drawer counted via `cash_drawer_counts` (306 system rows). | Yes |
| `RECONCILED` | Balanced against Z-report with zero or approved tolerance in `register_reconciliations`. | Yes |
| `PENDING` | Session still open or uncounted in `register_sessions` (306 system rows). | No |
| `FAILED` | Sanitation or calibration check out of tolerance; requires immediate corrective action. | No |

## 4. Reporting Caveats

- Store operational tables `store_tasks` and `store_task_completions` contain 0 rows; compliance audits must join directly to `sanitation_checks` and `register_reconciliations`.
- Store s03 closing records in `pos_s03_z_reports` run through 2026-08-16; queries for 2026-08-17 will show incomplete checklist settlements.
- Shift assignments in `shift_assignments` begin at 05:30 opening and end after 13:00 mid-shift transition templates.
- POS ticket net amount ($13,673.31 across 1,290 tickets) differs from tender settlement totals ($14,542.28) due to tip adjustments and non-cash reconciliation lines.