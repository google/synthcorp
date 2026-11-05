# Store s01 Staff Meeting Minutes - Week Ending 2026-08-07 18:00:00

Operational review for store s01 spanning 2026-08-01 through 2026-08-07: 782 tickets ($7,388.30 gross revenue), 1,754 ticket items, and 18 Z-reports logged.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Dial-in | Espresso grinder calibration recorded in `grinder_calibrations`, bounded between 18.0 and 38.0. |
| Customization Line | Modifier add-on stored in `receipt_line_modifiers` across 8 options in `modifier_options`. |
| Shift Allocation | Staff roster scheduled via `shift_templates` (opening 05:30 to mid-shift 13:00) into `shift_assignments`. |
| Goodwill Credit | Customer service recovery amount logged in `goodwill_credits` (98 occurrences chain-wide). |

## 2. Bespoke Metric Formulas and Thresholds

- **Average Ticket Value** = SUM(`pos_s01_tickets.total_amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`); s01 threshold target is $9.45 ($7,388.30 across 782 tickets).
- **Customization Attach Rate** = COUNT(`receipt_line_modifiers.modifier_id`) ÷ COUNT(`pos_s01_ticket_items.ticket_item_id`); chain baseline is 8,645 modifier records across 11,646 receipt lines.
- **Grinder Drift Variance** = Current `grinder_calibrations.setting` − Target `setting`; operational tolerance requires values to stay strictly within 18.0 to 38.0.
- **CS Resolution Average** = SUM(`goodwill_credits.amount`) ÷ COUNT(`goodwill_credits.id`); system baseline sits at $10.59 ($1,037.50 total over 98 records).

## 3. Shift and Training Encodings

| Stored value | Meaning | Counts toward shift labor |
| --- | --- | --- |
| `05:30` | Opening shift start time in `shift_templates`. | Yes |
| `13:00` | Mid-day shift start time in `shift_templates`. | Yes |
| `2026-08-07 15:00:00` | Completed customization training timestamp in `training_completions`. | No |

## 4. Reporting Caveats

- Store s01 recorded 18 Z-reports from 2026-08-01 through 2026-08-06; 2026-08-07 registers reconcile after the 17:00:00 simulation cutoff.
- Tender settlements ($7,863.55 across 758 tenders in `pos_s01_tenders`) exceed net ticket items ($7,581.25) due to tips and split payments.
- Drink customization training is verified across exactly 10 completion records in `training_completions` as of 2026-08-07 15:00:00.
- `view_food_safety_log_summary_2026_08_07` reports 0 rows prior to the evening close.