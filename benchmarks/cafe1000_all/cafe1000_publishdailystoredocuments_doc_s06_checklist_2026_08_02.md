# Store s06 Opening & Closing Operational Reference

Store s06 operational routines, register settlement, and sanitation tracking across the 2026-08-01 to 2026-08-02 logging period.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register end-of-day settlement batch in `pos_s06_z_reports` / `pos_z_reports`. |
| Register Session | Active cash handling period linking `register_sessions`, drawer counts, and terminal recons. |
| Shift Assignment | Scheduled work allocation from `shift_assignments` matching opening/closing templates (05:30 to 13:00). |
| Sanitation Check | Routine equipment and prep area sanitization logged in `sanitation_checks`. |

## 2. Operational Metrics

- **Store s06 Gross POS Revenue** = SUM(`total_amount`) across `pos_s06_tickets` = $696.74 (75 tickets, avg $9.29).
- **Store s06 Line Item Sales** = SUM(`item_price`) across `pos_s06_ticket_items` = $725.00 (168 items, avg $4.32).
- **Store s06 Tendered Amount** = SUM(`tender_amount`) across `pos_s06_tenders` = $730.18 (71 tenders, avg $10.28).
- **Grinder Calibration Threshold** = Espresso grinder run-time parameter strictly bounded between 18.0s and 35.0s in `grinder_calibrations`.

## 3. Register & Settlement Verification

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `pos_s06_z_reports` | Official end-of-day register settlement record (2 rows for store s06, 2026-08-01). | Yes |
| `cash_drawer_counts` | Verification counts conducted at open and close (36 network-wide rows). | Yes |
| `register_reconciliations` | Session balancing entry verifying cash drawer against tenders (36 network-wide rows). | Yes |
| `sanitation_checks` | Facility and surface sanitation log records (32 network-wide rows, 2026-08-01 to 2026-08-02). | No |

## 4. Reporting Caveats

- `store_task_templates` contains 12 definitions, but operational checklist executions (`store_tasks` and `store_task_completions`) have 0 rows; task auditing relies directly on POS reconciliations and sanitation logs.
- Store s06 recorded 2 `pos_s06_z_reports` entries on 2026-08-01 totaling $730.18 in settled tender vs. $696.74 ticket gross; tender surplus includes tips or change adjustments.
- System-wide food safety checklists reflect 2 logged summaries on 2026-08-01 and 1 on 2026-08-02 (`view_food_safety_log_summary`).
- Shift opening schedules correspond to shift template window starts beginning at 05:30.