# Store s07 Staff Meeting Minutes - Week Ending 2026-08-07 18:00:00

Staff operational review for store s07 covering 507 tickets, 1,093 ticket items, and 491 tender events spanning 2026-08-01 through 2026-08-07.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Scheduled staff deployment generated from `shift_templates` (05:30 to 13:00 windows) and tracked in `shift_assignments`. |
| Milk Alternative | Plant-based modifier logged in `pos_modifiers_raw` and `receipt_line_modifiers` carrying a standard $0.79 upcharge. |
| Hospitality Score | Customer service feedback tracked via `customer_surveys` (48 responses) and logged under `zd_satisfaction_ratings`. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Store s07 target is $9.00; actual period performance reached $9.03 ($4,577.00 across 507 tickets).
- **Basket Line Multiplier** = COUNT(`pos_s07_ticket_items.item_id`) ÷ COUNT(`pos_s07_tickets.ticket_id`). Target is ≥ 2.10 items per transaction; actual reached 2.16 (1,093 items on $4,723.75 gross).
- **Modifier Capture Rate** = SUM(`receipt_line_modifiers.amount`) ÷ COUNT(`receipt_lines.line_id`), referencing modifier unit charge of $0.79 across 8 catalog options.
- **Tender Variance** = SUM(`pos_s07_tenders.amount`) − SUM(`pos_s07_tickets.gross_amount`). Monitored per `pos_s07_z_reports` across 12 scheduled reporting runs ($4,925.26 tenders vs. $4,577.00 tickets).

## 3. Position & Workflow Encodings

| Stored value | Meaning | Counts toward labor |
| --- | --- | --- |
| `BAR_OPEN` | Primary barista shift starting at 05:30 template window. | Yes |
| `BAR_MID` | Workflow support and alternate milk jug sanitation rotation. | Yes |
| `HOSP_GREET` | Register hospitality lead handling queue management and survey cards. | Yes |
| `REST_OFF` | Unpaid meal or scheduled absence in `sched_breaks`. | No |

## 4. Reporting Caveats

- `pos_s07_z_reports` contains 12 closed batches from 2026-08-01 through 2026-08-06; transactions on 2026-08-07 remain unbatched until the 18:00:00 close.
- 491 tender transactions cover 507 tickets because promotions, comps, or multi-item tenders consolidate during payment checkout.
- Survey aggregations reflect 48 responses across 8 survey batches; individual barista satisfaction links must be mapped via `cs_tickets`.