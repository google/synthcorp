# Store s06 Opening and Closing Operational Reference

Operational reference for store s06 covering opening routines, register reconciliations, and sanitation checklists. Database state reflects 2026-08-01 through 2026-08-08 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement generated in `pos_s06_z_reports` (14 records). |
| Dial-In | Morning grinder calibration logged in `grinder_calibrations`; valid scale ranges 17.0 to 38.0. |
| Drawer Reconciliation | Variance calculation matching physical count (`cash_drawer_counts`) to session net tenders. |
| Sanitation Check | Food safety and cleaning check logged per daypart in `sanitation_checks`. |

## 2. Bespoke Metrics & Thresholds

- **Register Settlement Variance** = `actual_amount` − `expected_amount` from `register_reconciliations`. Variance must equal $0.00 to pass closing audit without escalation.
- **Average Tender Amount** = SUM(`pos_s06_tenders.amount`) ÷ COUNT(`pos_s06_tenders.ticket_id`). Store s06 baseline is $9.94 across 528 processed tenders ($5,247.74 total).
- **Ticket Item Average** = SUM(`pos_s06_ticket_items.amount`) ÷ COUNT(`pos_s06_ticket_items.item_id`). Store s06 baseline is $4.33 across 1,178 items ($5,096.00 gross).
- **Opening Grinder Tolerance** = `grinder_calibrations.setting` must register between 17.0 and 38.0 prior to morning shift service (earliest shift template: 05:30).

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `RECONCILED` | Drawer counted and matched against register session totals. | Yes |
| `UNBALANCED` | Register session closed with an active cash discrepancy. | Yes |
| `OPEN` | Shift or drawer session actively accepting transactions. | No |
| `PENDING` | Shift scheduled but opening checklist not yet certified. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task validation must query `pos_s06_z_reports`, `sanitation_checks`, and `register_reconciliations` directly.
- `pos_s06_tenders` gross amount ($5,247.74) exceeds `pos_s06_tickets` gross ($4,936.15 across 548 tickets) due to tip pool collections and non-ticket cash entries.
- Store s06 operational Z-reports cover 2026-08-01 through 2026-08-07; midday shift on 2026-08-08 remains open at simulation cut-off (15:30:00).
- Timestamps use America/Los_Angeles; opening procedures initiate at 05:30 per `shift_templates`.