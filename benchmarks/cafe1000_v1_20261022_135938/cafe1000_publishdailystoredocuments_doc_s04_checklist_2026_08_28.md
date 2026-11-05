# Store s04 Opening and Closing Checklist Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Register settlement record in `pos_s04_z_reports` (54 rows logged between 2026-08-01 and 2026-08-27). |
| Drawer Reconciliation | Terminal drawer count verification stored in `register_reconciliations` (504 rows total). |
| Sanitation Check | Daily opening and closing cleanliness audit logged in `sanitation_checks` (448 rows). |
| Dial-In | Grinder calibration routine recorded in `grinder_calibrations` (range: 15.0 to 38.0 across 450 rows). |

## 2. Metrics and Thresholds

- **Net Settled Sales** = SUM(`pos_s04_tickets.amount`); store s04 totals $26,094.90 across 2,242 tickets (average ticket $11.64).
- **Tendered Register Total** = SUM(`pos_s04_tenders.amount`); store s04 registers captured $27,595.14 across 2,147 tenders (average ticket $12.85).
- **Item Sales Verification** = SUM(`pos_s04_ticket_items.amount`); store s04 totals $26,881.85 across 5,910 line items (average $4.55).
- **Grinder Calibration Boundary** = `grinder_calibrations.setting` opening check threshold must fall within 15.0 to 38.0.

## 3. Settlement Status Codes

| Stored Value | Meaning | Counts in Settlement |
| --- | --- | --- |
| `RECONCILED` | Terminal balanced against drawer count in `register_reconciliations`. | Yes |
| `CLOSED` | Shift concluded with finalized entry in `pos_s04_z_reports`. | Yes |
| `OPEN` | Active terminal session in `register_sessions` pending closing checklist. | No |

## 4. Reporting Caveats

- Formal checklist execution tables `store_tasks`, `store_task_completions`, and `ops_mart_task_compliance` contain 0 rows; task verification must be inferred from `pos_s04_z_reports` and `sanitation_checks`.
- Store s04 Z-reports terminate on 2026-08-27; closing settlements for 2026-08-28 are unbatched as of simulation time 2026-08-28 15:30:00.
- Store s04 ticket rows (2,242) outnumber tender rows (2,147), reflecting partial voids or non-tendered registers.
- Water filtration checklist events in `water_filter_changes` (48 rows) appear only between 2026-08-07 and 2026-08-21, outside routine daily opening tasks.