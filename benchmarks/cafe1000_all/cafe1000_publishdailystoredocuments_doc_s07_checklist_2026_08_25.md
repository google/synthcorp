# Store s07 Opening and Closing Checklist Operational Reference

Operational logging for store s07: 2,023 tickets ($22,920.71 gross, $11.33 average ticket), 1,949 tenders ($24,362.55), and 48 Z-reports spanning 2026-08-01 to 2026-08-24.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning operational routines executed before 05:30 shift start (`shift_templates`). |
| Z-Report | Final register settlement record generated at closing (`pos_s07_z_reports`). |
| Register Reconciliation | Comparison of physical drawer cash counts to POS tender amounts (`register_reconciliations`). |
| Sanitation Check | Daily routine logging surface cleanings and line equipment sanitization (`sanitation_checks`). |

## 2. Metrics

- **Register Settlement Variance** = `actual_amount` − `expected_amount` from `register_reconciliations`. Any non-zero variance triggers drawer audit; chain cash variance equals -$29.00 across 306 entries.
- **Z-Report Completion Rate** = COUNT(`pos_s07_z_reports`) ÷ expected closing runs. Exactly 48 Z-reports generated across 24 operational days (2 registers).
- **Sanitation Routine Compliance** = completed log entries in `sanitation_checks` (400 records system-wide between 2026-08-01 and 2026-08-25).
- **Average Ticket Baseline** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`ticket_id`). Store s07 target threshold is $11.33 per ticket.

## 3. Status encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `COMPLETED` | Task or routine performed and verified by shift lead. | Yes |
| `RECONCILED` | Register session balanced with drawer count matches. | Yes |
| `PENDING` | Shift open; checklist or settlement awaiting end-of-day sign-off. | No |
| `EXCURSION` | Sanitation or equipment check outside operating thresholds. | No |

## 4. Reporting caveats

- `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` contain 0 rows; checklist verification queries must read directly from `pos_s07_z_reports`, `sanitation_checks`, and `register_reconciliations`.
- POS transaction and Z-report records for s07 terminate on 2026-08-24, while chain sanitation logs continue through 2026-08-25.
- Earliest opening template starts at 05:30; logs recorded before 05:30 group into the prior business day's closing shift.
- Tender settlements ($24,362.55 across 1,949 rows) exceed reported ticket amounts ($22,920.71 across 2,023 rows) due to multi-tender transactions and tip allocations.