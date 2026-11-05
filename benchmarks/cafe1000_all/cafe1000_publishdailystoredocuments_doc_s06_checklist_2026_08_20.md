# Store s06 Opening and Closing Checklist Reference

Store s06 operational baseline for 2026-08-01 through 2026-08-20: 1,625 tickets, 38 Z-reports, America/Los_Angeles timezone.

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS end-of-day register settlement report stored in `pos_s06_z_reports` (38 records). |
| Cash Reconciliation | Daily drawer balancing captured in `cash_drawer_counts` and `register_reconciliations` (360 chain-wide rows). |
| Sanitation Check | Hygiene routine logged in `sanitation_checks` (320 records, 2026-08-01 to 2026-08-20). |
| Dial-In Setting | Morning espresso calibration logged in `grinder_calibrations` (range 15.0 to 38.0). |

## Metric Formulas and Thresholds

- **Net POS Sales** = SUM(`pos_s06_tickets.total_amount`); totals $17,736.92 across 1,625 tickets with an average ticket of $10.92.
- **Tender Variance** = SUM(`pos_s06_tenders.amount`) - SUM(`pos_s06_tickets.total_amount`); tenders total $18,861.10 across 1,570 records ($12.01 average tender).
- **Line Item Revenue** = SUM(`pos_s06_ticket_items.amount`); totals $18,268.20 across 4,038 items with an average of $4.52 per item.
- **Grinder Calibration Range** = Setting value in `grinder_calibrations` must register between 15.0 and 38.0 during opening checklist verification.

## Reporting Caveats

- Store s06 timestamps use `America/Los_Angeles`; shift templates define opening tasks starting at 05:30 and midday handovers at 13:00.
- `pos_s06_z_reports` contains 38 settlement records between 2026-08-01 and 2026-08-19, representing exactly 2 Z-report closing settlements per operational day.
- Daily food safety verification views (`view_food_safety_log_summary_*`) contain 0 entries on 2026-08-07, 2026-08-13, 2026-08-15, and 2026-08-20; do not treat zero rows as store closure.
- POS export batches and store Z-reports close through 2026-08-19; checklist data for 2026-08-20 is incomplete as of simulation timestamp 2026-08-20 15:30:00.