# Store s01 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation logging for Store s01 as of 2026-08-21 15:30:00 (timezone: America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational terminal shift in `register_sessions` (378 system-wide, 60 Z-reports for s01). |
| Drawer Reconciliation | Cash count logged in `cash_drawer_counts` and balanced in `register_reconciliations`. |
| Sanitation Check | Food safety and cleaning inspection record stored in `sanitation_checks` (336 total rows). |
| Z-Report | Final end-of-day register settlement balancing tender totals against tickets. |

## Bespoke Metrics & Formulas

- **Store s01 POS Ticket Average**: SUM(`pos_s01_tickets.gross_amount`) ÷ COUNT(`pos_s01_tickets`) = $28,674.15 ÷ 2,605 = $11.01.
- **Store s01 Tender Variance**: SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_tickets.gross_amount`) = $30,554.56 − $28,674.15 = $1,880.41 across 2,526 tenders.
- **Grinder Calibration Threshold**: Target range between 15.0 and 38.0 dial units per `grinder_calibrations` (338 checks logged).
- **Daily Net Drawer Variance**: Evaluated from `int_cash_variances` (system total -$18.00 across 234 rows; flag shift if absolute variance > $0.00).

## Status Encodings

| Stored Value | Meaning | Verified for Close |
| --- | --- | --- |
| `ZREL` | Register release/reconciliation completed and verified. | Yes |
| `ACTIVE_L2` | Active supervisor shift verification level. | Yes |
| `A` | Sanitation inspection passed without corrective actions. | Yes |
| `B` | Minor sanitation defect; log closed with warning. | Yes |
| `C` | Critical temperature/sanitation failure requiring immediate remediation. | No |
| `D` | Register drawer imbalance unresolved; escalated to audit. | No |

## Reporting Caveats

- Store s01 raw terminal transactions (`pos_s01_tickets`: 2,605 rows, `pos_s01_z_reports`: 60 rows) span 2026-08-01 to 2026-08-20; 2026-08-21 sessions remain open mid-day.
- Water filter changes occur weekly; exactly 32 logs exist between 2026-08-07 and 2026-08-14.
- Shift templates open at 05:30 and latest close schedules run through 13:00 or store close; never join punches outside `shift_templates` bounds.
- Sanitation summaries in `ops_mart_food_safety_daily` (107 rows) only cover dates from 2026-08-12 to 2026-08-20.