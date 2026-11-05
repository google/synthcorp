# Store s04 Opening and Closing Checklist Reference

Operational checklist baseline for store s04 across the reporting window 2026-08-01 through 2026-08-15 in timezone `America/Los_Angeles`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement report in `pos_s04_z_reports` (30 completed records). |
| Cash Drawer Count | Physical cash count recorded per session in `cash_drawer_counts` (288 records across 18 registers). |
| Sanitation Check | Food safety and area cleaning routine logged in `sanitation_checks` (256 company-wide records). |
| Opening Window | Morning checklist execution starting at `05:30` per `shift_templates`. |

## 2. Metrics

- **Gross Ticket Revenue** = SUM(`pos_s04_tickets.total_amount`). Store s04 baseline is $13,427.47 across 1,265 tickets (average ticket $10.61).
- **Settled Tender Total** = SUM(`pos_s04_tenders.amount`). Store s04 baseline is $14,182.59 across 1,203 tenders (average tender $11.79).
- **Line Item Attach Rate** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Evaluated at 2.44 items per ticket (3,084 items totaling $13,818.30).
- **Cash Discrepancy** = Net variance in `int_cash_variances.variance_amount`. Evaluated across 144 records totaling -$6.00 (average -$0.04 per count).

## 3. Status Encodings

| Stored value | Meaning | Counts toward audit |
| --- | --- | --- |
| `ZREL` | Zero-balance / released tender settlement status code | Yes |

## 4. Reporting Caveats

- Operating window for `pos_s04_z_reports` closes on 2026-08-15; as of simulation timestamp `2026-08-16 15:30:00`, current-day registers are unclosed.
- Tables `store_tasks` and `store_task_completions` contain 0 rows; task verification relies on `store_task_templates` (12 templates) and `sanitation_checks` logs.
- Shifts strictly observe `America/Los_Angeles` timestamps between `05:30` (earliest open) and `13:00` (latest shift template).
- Equipment temperature compliance references 1,024 readings from `temperature_readings` alongside 256 sanitation checks.