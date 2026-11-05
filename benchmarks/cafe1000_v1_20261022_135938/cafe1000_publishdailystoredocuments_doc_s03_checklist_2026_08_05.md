# Store s03 Operational Checklist and Settlement Reference

Store s03 operational checklist execution rules covering opening preparation, cash settlement, and evening sanitation through 2026-08-05 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning verification cycle anchored to the earliest `shift_templates` window (05:30). |
| Z-Report | Final end-of-day settlement batch in `pos_s03_z_reports` (8 records total). |
| Drawer Reconciliation | Cash count validation against register tenders recorded in `register_reconciliations`. |
| Sanitation Check | Food-contact and facility cleaning records logged in `sanitation_checks` (80 records network-wide). |

## 2. Settlement Formulas & Thresholds

- **Register Settlement Variance** = SUM(`pos_s03_tenders.amount`) − SUM(`pos_s03_tickets.amount`). For s03, 304 tenders total $3,247.14 against 320 tickets totaling $3,072.04.
- **Store Average Ticket** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`). Store s03 baseline threshold is $9.60 across 320 tickets.
- **Line Item Average Price** = SUM(`pos_s03_ticket_items.amount`) ÷ COUNT(`pos_s03_ticket_items.item_id`). Evaluates to $4.29 across 737 items ($3,164.75 total).
- **Grinder Calibration Range** = Setting value stored in `grinder_calibrations`; must fall strictly within 18.0 to 38.0.

## 3. Operating Parameters & Encodings

| Stored value | Meaning | Settlement status |
| --- | --- | --- |
| `05:30` | Earliest shift template start time for store opening routines. | Counts |
| `13:00` | Latest shift template start time for mid-day and close changeover. | Counts |
| `America/Los_Angeles` | Local store operating timezone recorded in `stores`. | Counts |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification queries must derive compliance directly from `sanitation_checks` and POS tables.
- `pos_s03_z_reports` covers 2026-08-01 through 2026-08-04 (8 reports); 2026-08-05 closing reconciliation is pending as of simulation timestamp 15:30:00.
- POS ticket volume (320 tickets) exceeds tender count (304 tenders) due to untendered or voided transactions.
- Equipment calibrations in `grinder_calibrations` total 80 entries network-wide and must be validated before daily opening.