# Store s07 Staff Meeting Minutes - Week Ending 2026-08-28 18:00:00

Operational review for store s07 covering 2,284 tickets ($26,630.70 gross sales) and 6,016 ticket items through 2026-08-28 17:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Scheduled roster hours matched against 9 `shift_templates` spanning `05:30` to `13:00` start times. |
| Milk Alt Workflow | Recipe modification requiring alternate pitchers, tracked via `modifier_options` ($0.70 standard surcharge). |
| Hospitality Recovery | Comped replacement beverage issued for service delays, tracked via `actual_free_drink_count`. |
| Register Z-Session | End-of-day register reconciliation logged in `pos_s07_z_reports` (54 completed runs). |

## 2. Bespoke Metric Formulas and Thresholds

- **Milk Alternative Rate** = COUNT(`receipt_line_modifiers.modifier_id`) ÷ COUNT(`receipt_lines.receipt_line_id`) WHERE modifier group is alternative dairy; monitored via daily `oat_soy_mod_count`.
- **Free Drink Variance** = `actual_free_drink_count` − `target_free_drink_count`; positive variance flags unauthorized hospitality drinks.
- **Barista Item Throughput** = COUNT(`pos_s07_ticket_items.ticket_item_id`) ÷ SUM(`int_labor_hours.regular_hours`); benchmarked against store s07 baseline of 6,016 items.
- **Average Ticket Size** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`); s07 threshold is $11.66.

## 3. Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Active loyalty member account tagged on receipt. | Yes |
| `VOID` | Cancelled beverage or transaction line; 414 total in `receipt_voids`. | No |
| `COMP` | Service recovery drink cleared with zero balance. | No |
| `SETTLED` | Paid transaction; 2,202 store tenders in `pos_s07_tenders` ($28,297.41). | Yes |

## 4. Reporting Caveats

- Operating hours and timestamps use `America/Los_Angeles` time; shifts ending after 17:00:00 post to the next reporting batch.
- `pos_s07_z_reports` reflects 54 batch reconciliations through 2026-08-27; 2026-08-28 closes at shift completion.
- Alternate milk options across 11 `modifier_options` average $0.72 in `receipt_line_modifiers`; zero-priced remakes must not record positive values.
- Ticket items (6,016 rows at $4.56 average) exceed total tickets (2,284 rows) due to multi-beverage ordering.