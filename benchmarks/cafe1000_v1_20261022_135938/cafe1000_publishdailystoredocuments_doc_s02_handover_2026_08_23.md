# Store s02 Shift Handover Operational Reference

Operational context: Store s02, America/Los_Angeles timezone, evaluated at simulation timestamp 2026-08-23 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS checkout window from morning opening (shift template 05:30) to midday swap or close. |
| Drawer Reconciliation | Matching POS tender totals against counted cash in `cash_drawer_counts` and `register_reconciliations`. |
| Z-Report | Final daily register settlement export stored in `pos_s02_z_reports` (66 runs through 2026-08-22). |
| Midday Handover | Operational transfer between morning and closing teams; verifies drawer status and coverage. |

## Bespoke Metrics & Formulas

- **Session Gross Sales** = SUM(`pos_s02_tickets.amount`); cumulative Store s02 totals are 2,803 tickets and $31,299.80 ($11.17 average ticket).
- **Tender Realization Rate** = SUM(`pos_s02_tenders.amount`) ÷ SUM(`pos_s02_tickets.amount`); Store s02 tenders stand at $33,235.52 across 2,706 tender lines.
- **Drawer Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; threshold is $0.00. Chain variance across 270 log records is -$34.00.
- **Midday Staffing Coverage** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.shift_id`); shifts follow templates from 05:30 to 13:00 handover.

## Status Encodings

| Stored Value | Meaning | Counts in Session Reconciliation |
| --- | --- | --- |
| `OPEN` | Active midday session; drawer in service | No (in-progress) |
| `CLOSED` | Shift ended; ready for cash count | Yes |
| `RECONCILED` | Matched drawer count with POS tender logs | Yes |
| `ZREL` | Register release/batch balanced for daily roll-up | Yes |

## Reporting Caveats

- Store s02 Z-reports (`pos_s02_z_reports`) only cover completed dates 2026-08-01 through 2026-08-22; 2026-08-23 midday records remain in active `register_sessions`.
- Network-wide, 414 drawer reconciliations exist against 420 sessions, reflecting 6 unclosed or unreconciled drawers chainwide as of 15:30:00.
- POS ticket item sales ($32,286.35 across 7,117 lines) exceed net ticket sales ($31,299.80) due to line item discounts and midday promo offsets.
- Shift scheduling and punch validation must align to the local `America/Los_Angeles` boundary; crossing midnight offsets reporting dates.