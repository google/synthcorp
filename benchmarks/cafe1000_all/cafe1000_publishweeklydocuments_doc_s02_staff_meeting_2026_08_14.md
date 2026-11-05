# Store s02 Staff Meeting Minutes - Week Ending 2026-08-14 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Dial-In Consistency | Espresso calibration tracked in `grinder_calibrations`; valid grinder settings span 16.0 to 38.0. |
| Drink Customization | Beverage modifier selection in `modifier_options` (11 active options, base rate $0.70) logged in `receipt_line_modifiers`. |
| Shift Allocation | Labor deployment scheduled across 9 `shift_templates` (earliest start 05:30, latest start 13:00) stored in `shift_assignments`. |
| Goodwill Credit | Customer service recovery adjustment logged in `goodwill_credits` (201 records, $2,052.50 total). |

## Metric Formulas and Thresholds

- **Shift Comp Ratio** = SUM(`pos_discounts_raw.discount_amount`) ÷ SUM(`pos_tickets_raw.total_amount`), tracked in `rpt_shift_comp_ratio_daily` (store level average ticket $24.02).
- **Dial-In Waste Cost** = SUM(`waste_log.cost_amount`) WHERE `waste_type = 'DIAL_IN'`, monitored in `rpt_dial_in_wastage_daily`.
- **Customization Yield** = SUM(`receipt_line_modifiers.modifier_price`) ÷ COUNT(`receipt_lines.line_id`), evaluating average modifier revenue against the $0.74 benchmark.
- **Service Escalation Rate** = COUNT(`cs_escalations.escalation_id`) ÷ COUNT(`cs_tickets.ticket_id`), measured against 309 total escalations.

## Status Encodings

| Stored Value | Meaning | Counts Toward Meeting Review |
| --- | --- | --- |
| `COMPLETED` | Scheduled shift worked and matched in `stg_sched_time_clock`. | Yes |
| `TRAINED` | Course completion verified across 5 `training_courses`. | Yes |
| `ESCALATED` | Support inquiry raised to Tier-2 service in `cs_escalations` (309 rows). | Yes |
| `RECONCILED` | Terminal session balanced across 39 `pos_s02_z_reports`. | Yes |

## Reporting Caveats

- Store s02 register batch reports (`pos_s02_z_reports`, 39 records) run 2026-08-01 through 2026-08-13; transactions for 2026-08-14 up to simulation time 17:00:00 remain unclosed.
- `pos_s02_tickets` reflects 1,635 tickets ($16,443.08, avg $10.06), whereas tender lines total 1,566 records ($17,370.09) due to payment splitting and card tips.
- All 10 `training_completions` records are dated 2026-08-07 15:00:00; customizations before this date must not be graded against trained standards.
- Scheduling table `stg_sched_shifts` (374 rows) spans 2026-08-08 05:30 to 2026-08-13 13:00; whole-period labor queries must join base `shift_assignments`.