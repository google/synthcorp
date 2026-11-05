# Store s07 Opening and Closing Operational Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement balancing cash and tender totals (`pos_s07_z_reports`). |
| Opening Float | Morning drawer count performed at shift opening template 05:30 (`cash_drawer_counts`). |
| Dial-In | Daily espresso calibration verified in `grinder_calibrations` (operating range: 17.0–38.0). |
| Sanitation Check | Surface, equipment, and cold-line sanitation check logged in `sanitation_checks`. |

## 2. Bespoke Metrics

- **Register Settlement Discrepancy** = `pos_s07_tenders.amount` − `pos_s07_tickets.gross_amount`; across 2026-08-01 to 2026-08-07, s07 totals are $5,684.31 tendered across 564 payments versus $5,296.53 across 583 tickets.
- **Average Ticket Performance** = SUM(`pos_s07_tickets.gross_amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`); s07 standard baseline is $9.08 across 583 tickets.
- **Item Price Alignment** = SUM(`pos_s07_ticket_items.item_amount`) ÷ COUNT(`pos_s07_ticket_items.item_id`); s07 average item price is $4.32 across 1,266 line items.
- **Drawer Balancing Tolerance** = ABS(`cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`); variance exceeding $0.00 requires supervisor override in `register_reconciliations`.

## 3. Status Encodings

| Stored value | Meaning | Counts as verified |
| --- | --- | --- |
| `CLOSED` | Shift or register successfully reconciled and balanced in `register_reconciliations`. | Yes |
| `OPEN` | Shift or drawer active; terminal currently processing transactions. | No |
| `BALANCED` | Register tender variance is $0.00 upon running the Z-report. | Yes |
| `OUT_OF_SPEC` | Grinder calibration or sanitation threshold outside operating tolerance. | No |

## 4. Reporting Caveats

- `pos_s07_z_reports` contains exactly 14 reports (2 daily) spanning 2026-08-01 through 2026-08-07; evening settlement for 2026-08-08 is unposted as of simulation timestamp 2026-08-08 15:30:00.
- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification queries must join directly against `sanitation_checks` (128 system rows) and `pos_s07_z_reports`.
- Sanitation routines are recorded network-wide across 8 stores (16 checks per store across the 8-day operational window).
- Water filtration service is recorded on 2026-08-07 only (`water_filter_changes`, 16 entries).