# Store s01 Shift Handover Reference Note

Operational snapshot as of 2026-08-01 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS drawer allocation recorded in `register_sessions` and audited in `register_reconciliations`. |
| Midday Handover | Operational transition between morning opening shifts (05:30) and afternoon shifts (13:00). |
| Cash Audit | Physical currency count logged in `cash_drawer_counts` prior to session reconciliation. |
| Tip Pool Run | Shift tip balance recorded in `tip_pools` ($1,253.49 total across 8 records, averaging $156.69). |

## Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`receipts.total_amount`) ÷ COUNT(`receipts.id`); current baseline is $9.32 across 793 receipts ($7,389.32 total volume).
- **Line Modifier Attach Rate** = COUNT(`receipt_line_modifiers.id`) ÷ COUNT(`receipt_lines.id`); registers 1,338 modifier lines ($1,065.90) across 1,794 total receipt lines.
- **Grinder Calibration Bounds** = Measured setting in `grinder_calibrations.setting_value`; acceptable dial tolerance ranges from 20.0 to 35.0 across 16 logged calibrations.
- **Food Safety Check Completion** = COUNT(`sanitation_checks.id`) and COUNT(`temperature_readings.id`); requires 16 sanitation inspections and 64 temperature logs per operational daypart.

## Reporting Caveats

- Exactly 16 void events exist in `receipt_voids`; void transactions are excluded from net receipt totals.
- Staff coverage includes 70 `shift_assignments` matching 70 `time_punches` and 70 `break_records` across 9 shift templates.
- Register sessions reflect 18 balanced records across `registers`, `cash_drawer_counts`, and `register_reconciliations`.
- Product waste is isolated to `waste_log` (5 records) and must not be booked as customer refunds.