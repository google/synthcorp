# Store s05 Shift Handover Reference Note

Midday operational state for store `s05` through simulation timestamp 2026-08-14 15:30:00 (`America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift changeover cut point at 13:00 defined in `shift_templates`. |
| Z-Report | Final terminal reconciliation record in `pos_s05_z_reports` (26 closed reports). |
| Register Session | Terminal drawer assignment tracked across chain-wide `register_sessions` (252 total rows). |
| Cash Variance | Reconciliation variance derived from `cash_drawer_counts` and `register_reconciliations`. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Amount** = SUM(`pos_s05_tickets.amount`) ÷ COUNT(`ticket_id`); baseline is $10.31 across 1,077 tickets ($11,107.79 gross).
- **Items Per Ticket** = COUNT(`pos_s05_ticket_items.line_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`); baseline is 2.38 items (2,566 total items, $11,423.50 gross).
- **Tender Coverage Ratio** = SUM(`pos_s05_tenders.amount`) ÷ SUM(`pos_s05_tickets.amount`); baseline is 1.057 ($11,744.56 across 1,040 tenders).
- **Variance Out-of-Balance Threshold** = Cash drawer discrepancy in `int_cash_variances` where `variance_amount != 0.00`; triggers supervisor audit.

## 3. Status Encodings

| Stored value | Meaning | Counts toward shift totals |
| --- | --- | --- |
| `05:30` | Morning opening shift template start time in `shift_templates`. | Yes |
| `13:00` | Midday shift handover template boundary in `shift_templates`. | Yes |
| `America/Los_Angeles` | Active operational timezone in `stores` and `sched_locations`. | Yes |
| `ZREL` | Released member state recorded in `view_member_zrel_count_2026_08_14`. | No |

## 4. Reporting Caveats

- `pos_s05_z_reports` covers closed sessions only from 2026-08-01 through 2026-08-13 (26 records); the midday session on 2026-08-14 remains open as of 15:30:00.
- Store `s05` tender totals ($11,744.56, 1,040 rows) exceed ticket totals ($11,107.79, 1,077 rows) due to tip pool collections.
- Terminal configurations belong to the 18 active terminals provisioned in `pos_terminal_configs` across the 20 network stores.
- Store shift templates span strictly between 05:30 and 13:00; afternoon relief clock-ins occur under post-13:00 templates.