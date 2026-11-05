# Store s06 Checklist & Settlement Reference

Operational checklist rules, settlement metrics, and sanitation audit standards for store s06 in `America/Los_Angeles`.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Dial-in | Morning grinder calibration check logging setting (range 15.0–38.0) before morning opening shift (05:30). |
| Z-Report | Final register closing report in `pos_s06_z_reports` sealing daily sales and drawer balances. |
| Drawer Reconciliation | Variance check comparing closing counts in `cash_drawer_counts` against `register_reconciliations`. |
| Sanitation Check | Food safety and cold-storage verification routine logged in `sanitation_checks` and `temperature_readings`. |

## Metric Formulas & Thresholds

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`; threshold is $0.00.
- **Grinder Calibration Setting** = `grinder_calibrations.setting_value`; acceptable dial-in limits are 15.0 (min) to 38.0 (max).
- **POS Tender Total** = SUM(`pos_s06_tenders.amount`); benchmarks to $28,228.43 across 2,166 transactions.
- **Average Ticket Baseline** = SUM(`pos_s06_tickets.total_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`); baseline is $11.83 (2,240 tickets, $26,491.22 gross).

## Status Encodings

| Stored value | Meaning | Settled in reconciliation |
| --- | --- | --- |
| `CLOSED` | Shift finalized and Z-report generated. | Yes |
| `OPEN` | Active register session during store operating hours. | No |
| `VARIANCE` | Cash count discrepancy logged during settlement. | Yes |
| `AUDIT_HOLD` | Discrepancy flagged for managerial review. | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task verification relies on `pos_s06_z_reports` (54 records) and `sanitation_checks`.
- Operational window for `pos_s06_z_reports` spans 2026-08-01 through 2026-08-27; August 28 sessions remain open as of simulation time 2026-08-28 15:30:00.
- Tender gross ($28,228.43 across 2,166 records) exceeds ticket totals ($26,491.22 across 2,240 records) due to tips and card processing surcharges.
- Line item volume across POS s06 is 5,989 rows in `pos_s06_ticket_items` averaging $4.55 per item.