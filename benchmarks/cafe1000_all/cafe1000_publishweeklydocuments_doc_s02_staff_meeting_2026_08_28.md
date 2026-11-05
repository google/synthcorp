# Store s02 Staff Meeting Minutes - Week Ending 2026-08-28 18:00:00

## 1. Operational Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Scheduled staff assignments generated from `shift_templates` (earliest start 05:30, latest 13:00). |
| Dial-In | Espresso grinder adjustment recorded in `grinder_calibrations` within acceptable parameter range 15.0 to 38.0. |
| Customization | Beverage modifier selection mapped from `modifier_options` (11 active variants, $0.70 baseline average). |
| Z-Close | End-of-day register balancing stored in `pos_s02_z_reports` (81 sessions through 2026-08-27). |

## 2. Metric Formulas and Targets

- **Average Ticket Value** = SUM(`pos_s02_tickets.amount`) / COUNT(`pos_s02_tickets`). Store s02 target is $11.63 across 3,462 completed tickets.
- **Modifier Revenue Contribution** = SUM(`receipt_line_modifiers.amount`) / COUNT(`receipt_line_modifiers`). Target unit average is $0.72.
- **Dial-In Stability** = COUNT(`grinder_calibrations.calibration_id`) WHERE `setting` BETWEEN 15.0 AND 38.0 / Total Daily Pulls. Minimum threshold is 100%.
- **Tender Realization Ratio** = SUM(`pos_s02_tenders.amount`) / SUM(`pos_s02_tickets.amount`). Baseline ratio is 1.06 ($42,735.91 tenders vs $40,246.48 ticket totals).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Shift Labor / Sales |
| --- | --- | --- |
| `COMPLETED` | Fully tendered ticket or attended shift. | Yes |
| `ZREL` | Zero-charge promotional or reward drink line item. | Yes (Volume only) |
| `VOID` | Item cancelled prior to drink preparation. | No |
| `REFUND` | Settled ticket reversed post-handover (48 chain refunds total). | No |

## 4. Reporting Caveats

- `pos_s02_tickets` covers 3,462 transactions from 2026-08-01 through 2026-08-27; shifts ending 2026-08-28 after 17:00:00 are uncommitted in the raw export batch.
- Formal LMS records list 10 completions in `training_completions` (dated 2026-08-07); practical drink customization bar drills are not backfilled into LMS logs.
- Grinder settings outside 15.0–38.0 represent maintenance lockouts rather than active recipe dial-ins.
- Split tenders generate multiple rows in `pos_s02_tenders` (3,345 records) relative to net ticket count.