# Store s08 Shift Handover Reference

Store s08 midday handover reference at 2026-08-03 15:30:00 America/Los_Angeles. Audited against 163 POS tickets ($1,553.07 gross), 372 ticket items ($1,598.00), 157 tenders ($1,617.01), and 4 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Active `register_sessions` window transitioned from morning (open 05:30) to midday coverage. |
| Midday Count | Physical cash audit recorded in `cash_drawer_counts` prior to afternoon shift start. |
| Z-Report | Terminal closeout record in `pos_s08_z_reports`; 4 cycles executed between 2026-08-01 and 2026-08-02. |
| Shift Assignment | Scheduled labor allocation in `shift_assignments` (181 total records across network). |

## 2. Bespoke Metrics & Operational Thresholds

- **Average Ticket Amount** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; benchmark is $9.53 (163 tickets totaling $1,553.07).
- **Item Attach Rate** = COUNT(`ticket_item_id`) from `pos_s08_ticket_items` ÷ COUNT(`ticket_id`) from `pos_s08_tickets`; benchmark is 2.28 (372 items across 163 tickets).
- **Tender Over-Collection** = SUM(`amount`) from `pos_s08_tenders` − SUM(`gross_amount`) from `pos_s08_tickets`; baseline variance is +$63.94 ($1,617.01 tendered vs $1,553.07 rung).
- **Punctuality Variance** = (`clock_in` − `scheduled_start`) in minutes from `time_punches` and `shift_assignments`; flags exception if > 15 minutes.

## 3. Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `OPEN` | Active drawer session in `register_sessions`; accepting receipts. | Yes |
| `RECONCILED` | Balanced drawer count matching `register_reconciliations`. | Yes |
| `DISCREPANT` | Variance between physical count and system tenders exceeding $5.00. | Yes (requires sign-off) |
| `SUSPENDED` | Terminal locked during break windows in `sched_breaks`. | No |

## 4. Reporting Caveats

- POS tables (`pos_s08_tickets`, `pos_s08_z_reports`) capture closed dates 2026-08-01 through 2026-08-02; midday 2026-08-03 records remain in unbatched session buffers.
- Total tender gross ($1,617.01 across 157 tenders) exceeds ticket gross ($1,553.07) due to tip adjustments and over-tendering.
- Shift templates span 05:30 to 13:00; handovers at 15:30:00 reflect afternoon swing staffing under `time_punches`.
- The network contains 18 physical registers and 54 historical drawer reconciliation cycles; Store s08 operates a subset of these devices.