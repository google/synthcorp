# Store s06 Opening and Closing Operational Checklist

Operational verification for store s06 covering opening routines, register drawer reconciliations, and sanitation logs through 2026-08-19 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day POS settlement export in `pos_s06_z_reports`; 36 records generated between 2026-08-01 and 2026-08-18. |
| Grinder Calibration | Opening espresso dial-in logged in `grinder_calibrations` with settings bounded between 15.0 and 38.0. |
| Drawer Count | Physical cash verification logged in `cash_drawer_counts` at opening (05:30 shift start) and closing. |
| Sanitation Check | Routine cleanliness verification tracked in `sanitation_checks` (304 total rows system-wide). |

## 2. Bespoke Metrics

- **Register Settlement Variance** = SUM(`tender_amount`) from `pos_s06_tenders` ($17,615.77 across 1,478 records) − SUM(`ticket_amount`) from `pos_s06_tickets` ($16,577.62 across 1,531 records).
- **Average Ticket Value** = SUM(`ticket_amount`) ÷ COUNT(`ticket_id`) in `pos_s06_tickets`, evaluating to exactly $10.83.
- **Grinder Dial-In Target** = Daily opening setting verification in `grinder_calibrations` against allowed range [15.0, 38.0].
- **Line Item Attachment Rate** = COUNT(`item_id`) in `pos_s06_ticket_items` (3,776 lines) ÷ COUNT(`ticket_id`) in `pos_s06_tickets` (1,531 tickets), yielding 2.47 items/ticket.

## 3. Status Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `RECONCILED` | Terminal drawer count matches POS totals in `register_reconciliations`. | Yes |
| `CLOSED` | Shift ended; final Z-report generated in `pos_s06_z_reports`. | Yes |
| `OPEN` | Shift started per `shift_templates` (05:30); drawer count pending close. | No |
| `ERROR` | Sync discrepancies logged in `pos_sync_errors` (8 system-wide rows). | No |

## 4. Reporting Caveats

- Tables `store_tasks` and `store_task_completions` contain 0 rows; checklist compliance must be audited via `sanitation_checks` (304 rows) and `pos_s06_z_reports` (36 rows).
- Opening checklist shift template begins at 05:30; drawer opening counts must precede first transaction timestamps.
- Terminal gross tenders ($17,615.77) diverge from ticket revenue ($16,577.62) due to tips and multi-tender splits.
- POS data for store s06 cuts off at 2026-08-18; 2026-08-19 remains unreconciled at run time 15:30:00.