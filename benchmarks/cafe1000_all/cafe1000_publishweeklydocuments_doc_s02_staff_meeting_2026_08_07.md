# Store s02 Staff Meeting Minutes - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Dial-in Calibration | Grinder setting calibration maintained within range 18.0–38.0 (`grinder_calibrations`). |
| Customization Add-on | Receipt modifier item applied during order entry, averaging $0.79 per item (`receipt_line_modifiers`). |
| Shift Template | Pre-defined schedule shift with template starts spanning 05:30 to 13:00 (`shift_templates`). |
| Goodwill Credit | Customer service appeasement credit issued against escalated tickets, averaging $10.59 (`goodwill_credits`). |

## Bespoke Metrics and Thresholds

- **Grinder Calibration Setting**: Target dial-in value must remain between 18.0 and 38.0 via `grinder_calibrations.calibration_value`.
- **Modifier Attachment Rate** = COUNT(`receipt_line_modifiers.modifier_id`) ÷ COUNT(`pos_s02_ticket_items.item_id`); s02 logged 1,554 line items.
- **Average Ticket Value** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`pos_s02_tickets.id`); store baseline is $8.69 across 745 tickets ($6,471.99 gross).
- **Service Escalation Ratio** = COUNT(`cs_escalations.id`) ÷ COUNT(`cs_tickets.id`); current threshold is 1.0 (151 escalations out of 151 tickets).

## Status Encodings

| Stored value | Meaning | Counts toward operations |
| --- | --- | --- |
| `COMPLETED` | Drink customization training course finalized at 2026-08-07 15:00:00 (10 records). | Yes |
| `CLOSED` | Register terminal Z-report run and reconciled (18 store s02 Z-reports). | Yes |
| `ESCALATED` | Customer service complaint routed for manager intervention (151 tickets). | Yes |
| `MAINTAINED` | Water filter hardware exchange executed on 2026-08-07 (16 events). | Yes |

## Reporting Caveats

- Store s02 Z-reports cover 2026-08-01 through 2026-08-06 (18 reports); shifts completed on 2026-08-07 after 17:00:00 remain unbatched.
- POS gross sales for store s02 tickets ($6,471.99 across 745 tickets) differ from processed tenders ($6,858.63 across 715 tenders).
- All 10 recorded `training_completions` occurred simultaneously at 2026-08-07 15:00:00 immediately prior to shift realignment.
- Water filtration maintenance completed storewide on 2026-08-07; pre-change calibration readings must be filtered out of historical dial-in queries.