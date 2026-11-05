# Store s03 Opening and Closing Checklist Reference

Operational checklist execution, register reconciliation, and sanitation baseline for Store s03 across the 2026-08-01 through 2026-08-08 observation window.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register settlement summary stored in `pos_s03_z_reports` (14 total store reports). |
| Grinder Dial-In | Morning espresso calibration stored in `grinder_calibrations`; calibrated between 17.0 and 38.0. |
| Sanitation Check | Daily facility hygiene audit logged in `sanitation_checks` (128 chain-wide records). |
| Drawer Reconciliation | Cash settlement pairing `cash_drawer_counts` (144 records) and `register_reconciliations` (144 records). |

## 2. Bespoke Metrics & Thresholds

- **Ticket Average** = SUM(`pos_s03_tickets.amount`) ÷ COUNT(`pos_s03_tickets.id`); baseline is $9.25 across 560 tickets ($5,177.25 total).
- **Tender Collection Yield** = SUM(`pos_s03_tenders.amount`) ÷ COUNT(`pos_s03_tenders.id`); baseline is $10.29 across 536 tender rows ($5,514.50 total).
- **Line Item Basket Average** = SUM(`pos_s03_ticket_items.amount`) ÷ COUNT(`pos_s03_ticket_items.id`); baseline is $4.28 across 1,245 line items ($5,324.00 total).
- **Opening Grinder Dial-In Window** = Calibration setting on `grinder_calibrations` must sit within [17.0, 38.0].

## 3. Checklist Operational Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `pos_s03_z_reports` | Closing settlement verification (14 runs, gross $49,801.67 chain-wide). | Yes |
| `sanitation_checks` | Opening/closing clean routine (128 records, 2026-08-01 to 2026-08-08). | Yes |
| `temperature_readings` | Refrigeration log monitoring (512 records system-wide). | Yes |
| `water_filter_changes` | Preventative water system maintenance (16 records on 2026-08-07). | Yes |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification queries must derive compliance directly from `pos_s03_z_reports`, `sanitation_checks`, and `grinder_calibrations`.
- Store s03 operates under `America/Los_Angeles` local time; shift template starts range from 05:30 (opening) to 13:00 (mid/closing).
- Exactly 14 Z-reports exist for Store s03 (2 daily from 2026-08-01 to 2026-08-07); the 2026-08-08 closing report is pending the 15:30:00 simulation cutoff.
- `pos_s03_tickets` (560 rows) exclude pending voids and mobile orders, which settle separately under delivery partner tables.