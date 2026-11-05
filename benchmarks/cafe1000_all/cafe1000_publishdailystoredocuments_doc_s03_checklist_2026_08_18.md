# Store s03 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation verification for store s03 covering 2026-08-01 through 2026-08-18 (simulation timestamp: 2026-08-18 15:30:00; timezone: America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement record in `pos_s03_z_reports` (34 rows total, 2 per day across 17 closed operational dates). |
| Drawer Count | Physical cash audit logged in `cash_drawer_counts` at opening and shift closing before reconciliation. |
| Dial-In Calibration | Opening grinder burr setting verification logged in `grinder_calibrations` (valid range: 15.0 to 38.0 seconds/steps). |
| Sanitation Check | Food safety and surface hygiene verification recorded in `sanitation_checks` (288 company-wide records). |

## Bespoke Formulas and Thresholds

- **Cash Drawer Variance** = `actual_cash_amount` − `expected_cash_amount` from `register_reconciliations`. Net variance across chain is $-21.00 across 180 audit lines in `int_cash_variances`; threshold for mandatory incident logging is |variance| > $5.00.
- **Tender-to-Sales Delta** = SUM(`pos_s03_tenders.tender_amount`) − SUM(`pos_s03_tickets.ticket_total`). Store s03 totals: tenders $15,564.77 (1,324 rows) vs tickets $14,642.20 (1,373 rows).
- **Shift Opening Punctuality** = First `time_punches.clock_in` relative to `shift_templates.start_time` (store s03 opening template is 05:30).

## Status Code Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETE` | Task verified, logged, and signed off in register session. | Yes |
| `OVER_SHORT` | Cash count discrepancy resolved with manager override note. | Yes |
| `PENDING` | Open checklist item during active trade (pre-close). | No |
| `EXCEPTION` | Sanitation or equipment failure requiring vendor work order. | No |

## Reporting Caveats

- `pos_s03_z_reports` spans 2026-08-01 through 2026-08-17 (34 runs); 2026-08-18 active session is open until scheduled close.
- 1,152 `temperature_readings` and 288 `sanitation_checks` are recorded at unit level; do not inner join with `pos_s03_tickets` without aggregating to store date.
- Store replenishment and inventory sync runs at 13:00; mid-day checklists cannot verify final stock movements.