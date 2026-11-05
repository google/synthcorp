# Store s03 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal shift record in `register_sessions` (510 records) tied to hardware in `registers` (24 total). |
| Midday Handover | Shift changeover between morning (05:30 template start) and afternoon (13:00 template start). |
| Z-Report | Final register closure summary stored in `pos_s03_z_reports` (54 batches from 2026-08-01 to 2026-08-27). |
| Drawer Variance | Difference between actual count in `cash_drawer_counts` and expected in `register_reconciliations`. |

## Metric Formulas and Thresholds

- **Average Ticket** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 historical baseline is $11.77 across 2,202 tickets ($25,911.57 total).
- **Item Attach Rate** = COUNT(`pos_s03_ticket_items.item_id`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 baseline is 2.67 items per ticket (5,876 items totaling $26,675.10, averaging $4.54 per item).
- **Tender Ticket Ratio** = SUM(`pos_s03_tenders.amount`) ÷ COUNT(`pos_s03_tenders.tender_id`). Averages $12.93 across 2,129 tenders ($27,519.17 total).
- **Staff Attendance Rate** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`). Coverage ratio target is 1.00 (1,682 assignments matched to 1,682 punches and 1,682 `break_records`).

## Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active register session in `register_sessions`; accepting receipts. | Yes |
| `RECONCILED` | Closed register session confirmed in `register_reconciliations` (504 rows) and `cash_drawer_counts` (504 rows). | Yes |
| `SUSPENDED` | Paused session awaiting midday handover drawer verification. | No |
| `VOIDED` | Nullified ticket or line item logged in `receipt_voids` (414 rows systemwide). | No |

## Reporting Caveats

- As of simulation timestamp 2026-08-28 15:30:00, `pos_s03_z_reports` only contains settled batches through 2026-08-27; active midday transactions on 2026-08-28 remain unclosed in `register_sessions`.
- Tender totals ($27,519.17 across 2,129 records in `pos_s03_tenders`) exceed ticket totals ($25,911.57 across 2,202 records in `pos_s03_tickets`) due to over-tenders and split payments.
- All Store s03 operational logs, shifts, and timestamps evaluate under the `America/Los_Angeles` time zone.
- Midday shift handover aligns between shift template intervals starting at 05:30 and 13:00; break coverage must reconcile with `break_records`.