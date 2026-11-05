# Store s07 Staff Meeting Minutes - Week Ending 2026-08-14 18:00:00

Store s07 operational review for the period 2026-08-01 through 2026-08-14 (America/Los_Angeles).

## 1. Operational Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Scheduled staffing assigned via `shift_templates` (spans 05:30 to 13:00) recorded in `shift_assignments`. |
| Milk Alternative Workflow | Substitution modifiers drawn from `modifier_groups` (4 total) and `modifier_options` (11 options, $0.70 baseline). |
| Hospitality Resolution | Store-level customer remediations logged across `refund_requests` or credited via `goodwill_credits`. |

## 2. Metric Formulas and Thresholds

- **Shift Labor Adherence** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`), target 1.00 against assigned rosters.
- **Modifier Attach Rate** = COUNT(`receipt_line_modifiers.modifier_id`) ÷ COUNT(`pos_s07_ticket_items.item_id`), tracking milk alternatives across 2,618 store line items.
- **Goodwill Recovery Ratio** = SUM(`goodwill_credits.amount`) ÷ SUM(`pos_s07_tickets.net_total`), store threshold must not exceed 0.02 against $11,360.57 total ticket revenue.
- **Grinder Calibration Drift** = Deviation of `grinder_calibrations.setting` outside the store operating range of 16.0 to 38.0.

## 3. Shift and Workflow Encodings

| Stored value | Meaning | Counts toward labor / sales |
| --- | --- | --- |
| `ACTIVE` | Valid employee or operational register session in `registers` (18 network units). | Yes |
| `COMPLETED` | Fully served order or verified shift in `time_punches` (852 total system punches). | Yes |
| `VOID` | Cancelled line or ticket recorded in `receipt_voids` (210 system events). | No |
| `ZREL` | Reconciled register end-of-day summary; Store s07 generated 26 `pos_s07_z_reports`. | Yes |

## 4. Reporting Caveats

- Store s07 registers generated 1,095 tickets and 1,058 tenders ($12,148.52 gross); 37 tickets with split tenders or voids require joining `pos_s07_tickets` directly to `pos_s07_tenders`.
- Shift templates range strictly from 05:30 to 13:00; any late cover must be verified against `sched_time_clock` entries.
- Milk alternative substitutions must be filtered where `modifier_group_id` aligns with beverage recipes; do not count retail whole-bean packaging lots.
- Customer hospitality escalations from store s07 feed into the 309 system `cs_tickets` and must match corresponding `incident_reports` (25 company-wide).