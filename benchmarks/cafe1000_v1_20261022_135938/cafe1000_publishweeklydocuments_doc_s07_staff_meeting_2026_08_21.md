# Store s07 Staff Meeting Minutes - Week Ending 2026-08-21 18:00:00

Store s07 weekly operational review: 1,688 tickets, $18,233.88 gross ticket sales, 4,141 ticket items, and 40 Z-reports recorded through 2026-08-20.

## Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Scheduled floor placement from `shift_assignments` matching `shift_templates` (05:30 to 13:00). |
| Milk Alternative Workflow | Plant-based steaming protocol (oat, soy) isolated by dedicated pitchers to prevent allergen carryover. |
| Hospitality Comp | Remediation item granted for guest satisfaction, logged via `goodwill_credits`. |
| Dial-In Wastage | Espresso extraction calibration loss recorded in `rpt_dial_in_wastage_daily`. |

## Bespoke Metrics

- **Alternative Milk Mix** = COUNT(`receipt_line_modifiers.modifier_option_id`) ÷ COUNT(`receipt_lines.line_item_id`) for oat/soy modifiers at standard $0.70 surcharge (`modifier_options.price`).
- **Hospitality Recovery Rate** = SUM(`goodwill_credits.amount`) ÷ SUM(`receipts.total_amount`); target threshold is ≤ 0.020 (store gross baseline $18,233.88 across 1,688 tickets).
- **Shift Labor Adherence** = SUM(`time_punches.duration_hours`) ÷ SUM(`shift_assignments.planned_hours`); target threshold is 1.00 ± 0.05.
- **Shift Comp Ratio** = `rpt_shift_comp_ratio_daily.comp_amount` ÷ `rpt_shift_comp_ratio_daily.gross_sales`; floor tolerance threshold is < 0.015.

## Status Encodings

| Stored Value | Meaning | Counts Toward Labor / Sales |
| --- | --- | --- |
| `05:30` | Morning opening shift template. | Yes |
| `13:00` | Midday closing handover template. | Yes |
| `ZREL` | Zero-charge promotional release item. | No |
| `ACTIVE` | Operational register session in `register_sessions`. | Yes |

## Reporting Caveats

- Store s07 register sales total 1,688 tickets ($18,233.88) across 40 Z-reports; shift tallies for 2026-08-21 close on the 2026-08-22 batch.
- Milk alternative modifiers are recorded in `receipt_line_modifiers` at $0.70; complimentary substitutions must still ring through POS to decrement inventory.
- Hospitality comps in `goodwill_credits` are audited separately from cashier variances in `int_cash_variances`.
- Each barista shift punch in `time_punches` requires a paired entry in `break_records` to clear payroll exceptions.