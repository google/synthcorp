# Store s07 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation tracking across POS s07 operations (2026-08-01 through 2026-08-10).

## Terminology

| Term | Definition |
| --- | --- |
| POS s07 Ticket | One row in `pos_s07_tickets` representing an in-store order (744 total tickets, $7,188.98 gross revenue). |
| Z-Report | Final register daily balancing report in `pos_s07_z_reports` (18 completed store runs). |
| Tender Settlement | Transaction settlement logged in `pos_s07_tenders` (719 transactions, $7,685.04 settled). |
| Sanitation Check | Food safety and cleaning inspection record logged in `sanitation_checks` (160 enterprise rows). |

## Bespoke Metric Formulas & Thresholds

- **s07 Average Ticket Size**: SUM(`gross_amount`) / COUNT(`ticket_id`) from `pos_s07_tickets`. Baseline threshold is exactly $9.66 ($7,188.98 total across 744 tickets).
- **s07 Modifier Attach Rate**: COUNT(`pos_modifiers_raw` rows) / COUNT(`pos_ticket_items_raw` rows). Network baseline runs at 0.78 (11,663 modifiers over 14,991 items).
- **Cash Drawer Imbalance**: ABS(SUM(`actual_amount`) - SUM(`expected_amount`)) from `cash_drawer_counts` (180 reconciliation runs network-wide).
- **Grinder Dial-in Calibration**: Target grind size setting in `grinder_calibrations` must sit within [16.0, 38.0] during morning opening.

## Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `pos_s07_tickets` (744 rows) | Fulfilled store register tickets | Yes |
| `pos_s07_tenders` (719 rows) | Reconciled tender payments ($7,685.04) | Yes |
| `pos_s07_z_reports` (18 rows) | Closed shift reconciliation batches | Yes |
| `receipt_voids` (151 rows) | Cancelled transaction records | No |

## Reporting Caveats

- `pos_s07_z_reports` contains 18 records spanning 2026-08-01 to 2026-08-09; real-time activity on 2026-08-10 remains open until end-of-day settlement.
- `store_tasks` and `store_task_completions` currently contain 0 rows; task compliance relies on `sanitation_checks` (160 rows) and `register_reconciliations` (180 rows).
- Ticket line sums in `pos_s07_ticket_items` (1,690 lines, $7,404.90) exceed ticket totals ($7,188.98) due to promotional item-level discounts.
- Timecard coverage in `fct_time_punches` (128 rows) reflects active punches across 112 system employees; missing clock-out tasks flag checklist breaches.