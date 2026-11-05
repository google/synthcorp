# Store s06 Opening and Closing Checklist Reference

Operational checklist rules, register settlements, and sanitation tracking across store registers and shifts on 2026-08-01.

## Terminology

| Term | Definition |
| --- | --- |
| Opening Routine | Morning prep aligned to 05:30 shift templates; verifies equipment, temperatures, and initial drawer floats. |
| Register Settlement | Balancing physical drawer tallies in `cash_drawer_counts` against `register_reconciliations` per register session. |
| Sanitation Routine | Health compliance check logged in `sanitation_checks` alongside appliance entries in `temperature_readings`. |
| Grinder Calibration | Dial-in parameter recorded in `grinder_calibrations`; stores opening grind settings between 20.0 and 35.0. |

## Metrics & Thresholds

- **Cash Drawer Discrepancy** = `actual_amount` − `expected_amount` from `cash_drawer_counts`; threshold is exactly $0.00 variance before closing session approval.
- **Grinder Calibration Range** = `grind_setting` from `grinder_calibrations`; must sit within operational boundaries 20.0 to 35.0 during opening checklist completion.
- **Card Settlement Reconciliation** = SUM(`amount`) from `cardproc_transactions` ($1,107.50 across 64 records) matching batch totals in `card_settlements` ($161.71 across 8 batches, net of processor fees).
- **Sanitation Cadence** = Total records in `sanitation_checks` (16 rows system-wide on 2026-08-01); requires 2 logged checks per active operating location.

## Operational Checklist Status Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `sanitation_checks` | Sanitation protocol verified and logged (16 rows). | Yes |
| `register_reconciliations` | End-of-day register drawer balance verified (18 rows). | Yes |
| `cash_drawer_counts` | Physical cash audit performed (18 rows). | Yes |
| `store_tasks` | Template-driven task instances (0 rows in database). | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist audit queries must join directly against `sanitation_checks`, `grinder_calibrations`, and `register_reconciliations`.
- Network-wide, only 18 active `register_sessions` and 18 `cash_drawer_counts` exist across 20 stores on 2026-08-01.
- Temperature verification must read from `temperature_readings` (64 records), as `temperature_excursions` has 0 rows.
- Transaction void logging for closing settlement totals 16 records in `receipt_voids` across 793 total `receipts`.