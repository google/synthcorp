# Store s05 Opening and Closing Checklist Operational Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Routine | Shift prep logged from template starting at 05:30, covering grinder calibration and equipment prep. |
| Z-Report | Final end-of-day POS terminal settlement record stored in `pos_s05_z_reports`. |
| Register Reconciliation | Comparison of physical counts in `cash_drawer_counts` against tenders in `register_reconciliations`. |
| Sanitation Check | Food safety and surface hygiene log verified via `sanitation_checks` and `temperature_readings`. |

## 2. Bespoke Metrics and Thresholds

- **Grinder Calibration Tolerance** = Setting in `grinder_calibrations`; must register between 18.0 and 38.0 during morning setup.
- **Register Tender Settlement Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_z_reports.amount`); variance threshold is exactly $0.00 at day close.
- **Average Ticket Value** = SUM(`pos_s05_tickets.amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`); s05 benchmark baseline is $9.10 across 428 tickets ($3,894.32 gross revenue).
- **Item Attach Yield** = COUNT(`pos_s05_ticket_items.item_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`); s05 baseline is 2.21 items per ticket (947 items total).

## 3. Status and Checklist Encodings

| Stored value | Meaning | Settled / Valid |
| --- | --- | --- |
| `05:30` | Standard opening shift start stored in `shift_templates`. | Yes |
| `13:00` | Mid-day shift transition template stored in `shift_templates`. | Yes |
| `pos_s05_z_reports` | Terminal closeout batch (10 records generated 2026-08-01 to 2026-08-05). | Yes |
| `pos_sync_errors` | System POS synchronization failure (2 global estate records). | No |

## 4. Reporting Caveats

- Store s05 recorded 10 Z-reports across 2026-08-01 through 2026-08-05; no closing settlement exists for 2026-08-06 as of simulation time 15:30:00.
- Store s05 tender gross ($4,146.90 across 413 transactions) exceeds ticket net ($3,894.32 across 428 tickets) due to multi-item payment and tip allocations.
- All store open/close logging operates strictly under time zone `America/Los_Angeles`.
- Sanitation checks (96 network-wide entries) and temperature logs (384 entries) cover the full operational window of 2026-08-01 to 2026-08-06.