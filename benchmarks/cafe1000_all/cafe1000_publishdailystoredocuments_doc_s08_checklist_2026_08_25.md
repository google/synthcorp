# Store s08 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation verification for store s08 (operational window 2026-08-01 to 2026-08-25).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning tasks completed prior to trading, spanning grinder calibration and temperature logs. |
| Z-Report | Final register settlement summary closing out a daily session; store s08 has 48 rows in `pos_s08_z_reports`. |
| Cash Drawer Count | Daily count recorded in `cash_drawer_counts` (450 total system rows) against drawer target. |
| Sanitation Check | Routine cleanliness and equipment inspection logged in `sanitation_checks` (400 system rows). |

## 2. Bespoke Metrics & Thresholds

- **Store s08 Register Ticket Average**: `pos_s08_tickets.gross_revenue` / `pos_s08_tickets.volume` ($23,923.92 / 2,132 tickets = $11.22 average ticket).
- **Store s08 Tender Variance**: SUM(`pos_s08_tenders.amount`) − SUM(`pos_s08_tickets.amount`) ($25,498.98 across 2,058 tenders vs $23,923.92 gross ticket revenue).
- **Dial-in Wastage Limit**: Grinder calibration thresholds must remain within 15.0 to 38.0 based on `grinder_calibrations` (402 rows).
- **Sanitation Log Compliance**: Zero food safety violations per store day; validated via `view_food_safety_log_summary` (ranging 0 to 4 daily events).

## 3. Status Encodings

| Stored value | Meaning | Counts toward checklist completion |
| --- | --- | --- |
| `ACTIVE_L2` | Active verified store operational status | Yes |
| `ZREL` | Validated member register release status | Yes |
| `COMPLETED` | Fully executed register reconciliation or sanitation task | Yes |
| `HOLD` | Quality or sanitation hold (`quality_holds` = 0) | No |

## 4. Reporting Caveats

- `store_task_completions` and `store_tasks` contain 0 rows; task verification relies directly on `sanitation_checks` (400 rows) and `register_reconciliations` (450 rows).
- POS export reconciliation for store s08 spans 2026-08-01 through 2026-08-24 (`pos_s08_z_reports` = 48); August 25 is partial at 15:30:00.
- Store s08 ticket items count 5,450 records totaling $24,635.50 (average $4.52/item); never mix raw tickets with item-level lines.
- Shift assignments span 05:30 opening to 13:00 closing shifts from `shift_templates` (9 templates, 1,527 punch records).