# Store s05 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Task | Operational routines performed prior to trade (earliest shift template 05:30), covering drawer setup and grinder calibration. |
| Z-Report | POS end-of-day register settlement; logged in `pos_s05_z_reports` (6 rows, 2026-08-01 to 2026-08-03). |
| Register Settlement | Balancing physical currency against terminal records across `cash_drawer_counts` and `register_reconciliations`. |
| Sanitation Routine | Station cleanliness and food safety inspection recorded in `sanitation_checks` (64 rows across network). |

## 2. Metrics

- **Settlement Cash Variance** = `actual_amount` − `expected_amount` from `register_reconciliations`; variances exceeding ±$5.00 require manager sign-off.
- **Grinder Calibration Threshold** = `calibration_value` from `grinder_calibrations`; valid dial-in operational range is 18.0 to 38.0.
- **Store s05 Average Ticket** = SUM(`pos_s05_tickets.total_amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`); baseline is $8.83 across 261 tickets ($2,303.49 total).
- **Tender-to-Ticket Settlement Ratio** = SUM(`pos_s05_tenders.amount`) ÷ SUM(`pos_s05_tickets.total_amount`); store s05 ratio is $2,424.07 ÷ $2,303.49 across 249 tenders.

## 3. Status Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `OPEN` | Morning drawer seeded and opening tasks underway. | No |
| `CLOSED` | Shift ended, cash count verified, and register drawer locked. | Yes |
| `RECONCILED` | Register settlement balanced against `pos_s05_z_reports`. | Yes |
| `FLAGGED` | Cash drawer discrepancy or grinder calibration out of tolerance (outside 18.0–38.0). | No |

## 4. Reporting Caveats

- Workflow definitions exist in `store_task_templates` (12 rows), but execution tables `store_tasks` and `store_task_completions` contain 0 rows; checklists rely on POS and log table telemetry.
- Store s05 settlement reports in `pos_s05_z_reports` cover 2026-08-01 through 2026-08-03; operational data for 2026-08-04 remains unclosed until the end-of-day sequence.
- Total tender value in `pos_s05_tenders` ($2,424.07, 249 rows) differs from ticket gross ($2,303.49, 261 rows) due to tip line allocations and payment adjustments.
- Opening shift template starts at 05:30; any tickets timestamped prior to 05:30 indicate missing checklist execution controls.