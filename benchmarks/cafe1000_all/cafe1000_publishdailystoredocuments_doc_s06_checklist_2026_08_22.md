# Store s06 Opening and Closing Checklist Reference

Operational checklist standards for store s06 across opening dial-in, register settlement verification, and sanitation routines.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day settlement export; s06 holds 42 runs in `pos_s06_z_reports` (2026-08-01 to 2026-08-21). |
| Grinder Dial-in | Morning espresso calibration logged in `grinder_calibrations`; valid range is 15.0 to 38.0. |
| Drawer Reconciliation | Cash count balancing `cash_drawer_counts` against `register_reconciliations` (396 network rows). |
| Sanitation Check | Daily routine sanitation inspection logged in `sanitation_checks` (352 network rows). |

## Metric Formulas & Thresholds

- **Settlement Net Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.total_amount`). For s06, tenders sum to $21,169.40 (1,712 records) versus $19,887.96 ticket revenue (1,775 tickets).
- **Average Ticket Baseline** = `pos_s06_tickets.total_amount` ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 baseline is $11.20.
- **Item Attach Rate** = COUNT(`pos_s06_ticket_items.item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 operates at 2.54 items/ticket (4,514 items over 1,775 tickets).
- **Dial-in Calibration Limits** = Allowed grind parameters read from `grinder_calibrations.setting_value` must fall strictly between 15.0 and 38.0.

## Status Encodings

| Stored Value | Meaning | Checklist Complete |
| --- | --- | --- |
| `Z_CLOSED` | Register settled; matches 42 entries in `pos_s06_z_reports`. | Yes |
| `RECONCILED` | Drawer balance verified; 396 rows across `register_reconciliations`. | Yes |
| `PASSED` | Sanitized surface/equipment verified in `sanitation_checks`. | Yes |
| `OPEN` | Shift template initiated at 05:30 opening; awaiting close. | No |

## Reporting Caveats

- `pos_s06_z_reports` contains 42 records covering 21 dates (2026-08-01 to 2026-08-21); two Z-reports run per store day (morning register open and evening register close).
- The earliest shift template begins at 05:30 and mid-shift transition occurs at 13:00; settlement audits run prior to 13:00 reflect opening drawer verification only.
- Daily sanitation summaries in `view_food_safety_log_summary_2026_08_07` and `view_food_safety_log_summary_2026_08_13` have 0 rows; queries must outer-join to `sanitation_checks`.
- POS register export tables only cover activity through 2026-08-21; 2026-08-22 operating events reside in primary operational tables up to simulation time 15:30:00.