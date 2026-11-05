# Store s04 Staff Meeting Minutes - Week Ending 2026-08-14 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Scheduled staffing assignment in `shift_assignments` tied to `shift_templates` (05:30 to 13:00). |
| Sanitation Check | Food safety and cleaning verification log recorded in `sanitation_checks`. |
| Ticket Item Mix | Ordered item lines within `pos_s04_ticket_items` attached to a store ticket. |
| Register Close | End-of-day drawer and session reconciliation captured in `pos_s04_z_reports`. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s04_tickets.total_amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`); Store s04 baseline is $10.44 across 1,114 tickets ($11,626.75 total).
- **Items Per Ticket** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`); operational target is ≥ 2.40 (current is 2.41 across 2,684 item rows).
- **Shift Punch Adherence** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); requires 1.00 ratio (852 punches across 852 assignments).
- **Inspection Finding Limit** = COUNT(`inspection_findings.finding_id`); threshold is 0 unresolved findings after the 2026-08-10 health inspection.

## 3. Status Encodings

| Stored value | Meaning | Counts toward shift compliance |
| --- | --- | --- |
| `ACTIVE` | Barista completed assigned work hours on shift | Yes |
| `BREAK` | Rest or meal period recorded in `break_records` | No |
| `PASSED` | Sanitation standard verified compliant | Yes |
| `FLAGGED` | Temperature or sanitation reading out of spec | No |

## 4. Reporting Caveats

- `pos_s04_tickets` (1,114 rows) and `pos_s04_z_reports` (26 rows) cover 2026-08-01 through 2026-08-13; trade on 2026-08-14 is incomplete prior to evening Z-report batch generation.
- Tenders in `pos_s04_tenders` total 1,059 records ($12,277.93 gross), diverging from ticket count due to split tenders and electronic gratuities.
- Food safety summaries in `view_food_safety_log_summary_2026_08_13` reflect 0 recorded logs, triggering manager escalation for the 2026-08-14 review.
- Absence tracking in `time_off_requests` ends on 2026-08-11 (9 total system rows); post-meeting unworked shifts for 2026-08-12 to 2026-08-14 lack pre-filed approval keys.