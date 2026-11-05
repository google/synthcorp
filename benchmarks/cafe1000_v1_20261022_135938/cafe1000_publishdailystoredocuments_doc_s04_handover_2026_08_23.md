# Store s04 Shift Handover Reference Note

Simulation snapshot as of 2026-08-23 15:30:00. Store s04 operates in timezone `America/Los_Angeles` across 1,841 POS tickets ($20,596.92 gross revenue) and 44 POS Z-reports.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active cashier shift mapped in `register_sessions` (420 total across chain, 2026-08-01 to 2026-08-23). |
| Z-Report | Final register end-of-shift balancing report stored in `pos_s04_z_reports` (44 rows for s04). |
| Cash Drawer Count | Physical drawer balance audit captured in `cash_drawer_counts` (414 rows chain-wide). |
| Midday Handover | Operational transition window between morning (open–11:00) and midday shifts (shift template window 05:30 to 13:00). |

## Bespoke Metric Formulas & Thresholds

- **s04 Average Ticket Size** = SUM(`pos_s04_tickets.amount`) ÷ COUNT(`pos_s04_tickets.id`). Actual s04 baseline is $11.19 ($20,596.92 across 1,841 tickets).
- **s04 Tender Coverage** = SUM(`pos_s04_tenders.amount`) ÷ COUNT(`pos_s04_tenders.id`). Actual s04 tender average is $12.35 across 1,762 tender rows ($21,763.94 total).
- **Store Item Rate** = COUNT(`pos_s04_ticket_items.id`) ÷ COUNT(`pos_s04_tickets.id`). Actual s04 rate is 2.55 items/ticket (4,696 items, $21,216.70 line gross).
- **Drawer Discrepancy Flag** = Absolute difference between `cash_drawer_counts.actual_amount` and expected tender total. Escalation threshold is > $0.00 (system cash variance across 270 int records totals -$34.00).

## Status Codes & Register Encodings

| Stored Value | Meaning | Counts Toward Reporting |
| --- | --- | --- |
| `ACTIVE_L2` | Fully open register session handling live counter tenders | Yes |
| `ZREL` | Reconciled register batch verified against POS Z-report | Yes |
| `VOID` | Voided line item or ticket logged in `pos_voids_raw` (306 rows chain) | No |
| `REFUND` | Processed refund transaction via `refunds` (40 rows, $264.00 chain-wide) | No |

## Reporting Caveats

- POS tickets for Store s04 run from 2026-08-01 through 2026-08-22 in `pos_s04_tickets`; active 2026-08-23 midday sessions remain in open register status until the final Z-report cut.
- Shift assignments in `shift_assignments` (1,404 rows chain-wide) use standard templates spanning earliest start 05:30 to latest handover 13:00.
- Online orders through `dd_orders` (1,297 rows chain) and `ue_orders` (1,227 rows chain) route directly into POS streams and must be distinguished from physical drawer tenders.