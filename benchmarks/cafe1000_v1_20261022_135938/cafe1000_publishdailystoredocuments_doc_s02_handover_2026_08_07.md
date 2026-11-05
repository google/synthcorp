# Store s02 Shift Handover Reference Note

Simulation snapshot as of 2026-08-07 15:30:00 (`America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal shift cycle tracked in `register_sessions` and verified in `register_reconciliations`. |
| Z-Report | Shift terminal closure record stored in `pos_s02_z_reports` (18 closed runs through 2026-08-06). |
| Handover Tender | Net collected funds logged in `pos_s02_tenders` across cash, card, and gift tenders. |
| Midday Window | Operational shift change between morning (05:30) and afternoon (13:00) shift schedules. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Amount** = SUM(`pos_s02_tickets.amount`) ÷ COUNT(`ticket_id`). Store s02 standard baseline is $8.69 ($6,471.99 across 745 tickets).
- **Item Attach Rate** = COUNT(`pos_s02_ticket_items.item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Baseline threshold is 2.08 items/ticket (1,554 items across 745 tickets).
- **Tender Collection Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.amount`). Yields +$386.64 ($6,858.63 collected across 715 tenders vs $6,471.99 ticket gross).
- **Average Item Price** = SUM(`pos_s02_ticket_items.amount`) ÷ COUNT(`item_id`). Current baseline evaluates to $4.30 across 1,554 line items.

## 3. Shift and Schedule Encodings

| Stored value | Meaning | Counts toward shift coverage |
| --- | --- | --- |
| `05:30` | Earliest template opening shift in `shift_templates`. | Yes |
| `13:00` | Midday template afternoon shift in `shift_templates`. | Yes |
| `America/Los_Angeles` | Store operational timezone in `stores` and `sched_locations`. | Yes |

## 4. Reporting Caveats

- `pos_s02_z_reports` records cover 2026-08-01 through 2026-08-06 (18 runs); the 2026-08-07 midday handover operates mid-session prior to end-of-day Z-generation.
- `pos_s02_tenders` volume (715 rows) is lower than `pos_s02_tickets` (745 rows), reflecting split tenders, multi-tender transactions, or unpaid slips.
- `view_food_safety_log_summary_2026_08_07` displays 0 rows at 15:30:00; morning food safety checks require manual verification against `sanitation_checks`.
- Staff training events logged at 2026-08-07 15:00:00 in `training_completions` (10 rows network-wide) must be verified prior to station rotation.