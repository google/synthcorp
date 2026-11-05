# Store s02 Staff Meeting Minutes - Week Ending 2026-08-21 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Dial-In | Morning grinder adjustment logged in `grinder_calibrations`; target setting spans 15.0 to 38.0. |
| Customization | Drink modifier selection logged in `receipt_line_modifiers` across 11 `modifier_options`. |
| Shift Allocation | Roster slot matched from `shift_templates` (05:30 to 13:00) recorded in `shift_assignments`. |
| Escalation | Customer priority issue routed to support, recorded in `cs_escalations` (487 total rows). |

## Bespoke Metrics & Thresholds

- **Dial-in Wastage Rate** = SUM(`waste_cost`) ÷ SUM(`gross_revenue`) via `rpt_dial_in_wastage_daily`; target must not exceed 2.0% per store-day.
- **Modifier Attach Ratio** = COUNT(`receipt_line_modifiers`) ÷ COUNT(`receipt_lines`); s02 generated 6,284 ticket items against chainwide 27,984 modifiers.
- **Shift Comp Ratio** = SUM(`comp_amount`) ÷ SUM(`gross_revenue`) from `rpt_shift_comp_ratio_daily`; flags review if exceeding $24.81 average daily ticket comp.
- **Customization Training Rate** = COUNT(`training_completions`) ÷ COUNT(`employees`); s02 requires 100% completion across all 5 `training_courses`.

## Status Encodings

| Stored value | Meaning | Counts toward labor / service |
| --- | --- | --- |
| `ACTIVE_L2` | Certified barista cleared for independent shift allocation. | Yes |
| `TRAINEE` | Barista requiring supervised shift pairing during rush hours. | Yes |
| `ZREL` | Complimentary drink redemption; verified zero-charge line item. | No |
| `ESCALATED` | Unresolved floor service issue logged in `cs_tickets`. | Yes |

## Reporting Caveats

- `pos_s02_z_reports` contain 60 closed session logs running 2026-08-01 through 2026-08-20; 2026-08-21 reconciles post-18:00:00.
- Store s02 operational volume stands at 2,537 POS tickets ($27,587.74) and 2,450 tenders; online dispatches report under `fct_online_orders`.
- Documented training completions occurred 2026-08-07 15:00:00 (10 records chainwide); unrecorded peer sessions are non-auditable.
- Grinder calibration values outside the 15.0–38.0 boundary reflect mechanical maintenance flags rather than standard recipe adjustments.