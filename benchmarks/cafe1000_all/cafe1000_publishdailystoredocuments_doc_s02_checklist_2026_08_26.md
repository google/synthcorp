# Store s02 Opening and Closing Checklist Operational Reference

Operational context: Store `s02` operating window 2026-08-01 through 2026-08-26, covering 3,199 raw tickets ($36,540.45 gross revenue), 75 POS Z-reports, register settlements, and sanitation logs.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final daily register reading from `pos_s02_z_reports` (75 rows) / `pos_z_reports` used to balance drawer totals. |
| Drawer Reconciliation | Matching physical drawer counts (`cash_drawer_counts`, 468 total rows) against system tallies (`register_reconciliations`, 468 rows). |
| Dial-In Wastage | Opening espresso calibration loss tracked in `grinder_calibrations` (range 15.0–38.0) and logged to `waste_log`. |
| Sanitation Check | Food safety and area sanitization audits recorded across 416 chain-wide records in `sanitation_checks`. |

## 2. Bespoke Metric Formulas & Thresholds

- **Store s02 Ticket Average**: `pos_s02_tickets.amount` SUM ÷ COUNT = $11.42 (from 3,199 tickets, $36,540.45 gross).
- **Store s02 Tender Average**: `pos_s02_tenders.amount` SUM ÷ COUNT = $12.56 across 3,091 records totaling $38,812.25.
- **Tender Variance**: `pos_s02_tenders` Gross ($38,812.25) − `pos_s02_tickets` Gross ($36,540.45) = +$2,271.80 net split/tip delta.
- **Grinder Calibration Threshold**: Stored calibration value must sit between 15.0 and 38.0; values outside this trigger dial-in recleaning.

## 3. Register Settlement & Task Encodings

| Stored value | Meaning | Settles drawer |
| --- | --- | --- |
| `Z_REPORT` | End-of-day register closing report in `pos_s02_z_reports` (75 runs). | Yes |
| `RECON_BALANCED` | Drawer variance within tolerance in `register_reconciliations`. | Yes |
| `CARD_SETTLED` | POS batch closed in `card_settlements` (208 corporate batch rows). | Yes |
| `PASS` | Completed routine in `sanitation_checks` (416 system records). | N/A |

## 4. Reporting Caveats

- `store_task_templates` contains 12 templates, but `store_tasks` and `store_task_completions` contain 0 rows; checklists verify strictly via `pos_s02_z_reports`, `sanitation_checks`, and `temperature_readings` (1,665 rows).
- POS Z-reports for store `s02` conclude on 2026-08-25 (75 records); do not expect completed closing runs for 2026-08-26 prior to the 15:30:00 simulation timestamp.
- Store hours and opening/closing override tables (`store_hours`, `store_openings`, `store_closures`) contain 0 rows; operating windows derive from shifts and POS timestamps in `America/Los_Angeles`.