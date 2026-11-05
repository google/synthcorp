# Opening and Closing Checklist — Reference Note (2026-08-10 15:30:00)

Operational verification for `business_date = '2026-08-10'` across 2 active `registers` (20 `register_sessions` and 20 `register_reconciliations` from `2026-08-01` to `2026-08-10`) and 15 `equipment` units (80 `temperature_readings`, 20 `sanitation_checks`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One row in `register_sessions` bounded by `opened_at` (`05:30:00`) and `closed_at` (`14:00:00`), initiated by `opened_by_employee_id`. |
| Drawer Reconciliation | Pairing of `cash_drawer_counts` (20 rows) and `register_reconciliations` (20 rows) to verify physical cash at close. |
| Closing Cold-Hold | Post-close `temperature_readings` (`reading_id` 73–80) logged between `14:00:07` and `14:56:02` across 4 refrigeration units (`equipment_id` 7, 8, 9, 10). |
| Station Sign-off | Daily `sanitation_checks` rows paired with equipment inspection (`passed_sanitation_checks`, `failed_sanitation_checks`). |

## 2. Metrics & Formulas

- **Drawer Over/Short (`over_short`)** = `cash_counted - cash_expected`. On `2026-08-10`: `register_id = 1` (opened by `employee_id = 13`) posted `$355.54 - $355.04 = $0.50`; `register_id = 2` (opened by `employee_id = 6`) posted `$142.98 - $144.48 = -$1.50`.
- **Net Daily Cash Variance** = `SUM(over_short)` across all `registers` for a `business_date` (`-$1.00` on `2026-08-10` on `$498.52` counted vs. `$499.52` expected).
- **Cold-Hold Compliance Rate** = `SUM(within_range) / COUNT(reading_id)` for the closing window. On `2026-08-10`, 8 of 8 readings (`35.0` °F to `40.0` °F) scored `1.00`.
- **Sanitation Pass Ratio** = `passed_sanitation_checks / (passed_sanitation_checks + failed_sanitation_checks)` per equipment unit (`2 / 2 = 1.00` across all 4 refrigerated units on `2026-08-10`).

## 3. Encodings & Equipment Mapping

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` ≤ `40.0` °F (`35.0` °F–`40.0` °F observed on `2026-08-10`). | Yes |
| `within_range = 0` | `temperature_f` exceeds cold-hold threshold. | No |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` (`reading_id` 76, 79: `36.5` °F, `36.0` °F). | Yes |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` (`reading_id` 73, 75: `40.0` °F, `37.5` °F). | Yes |
| `equipment_id = 9` | `Pastry Display Case` (`reading_id` 77, 78: `35.5` °F, `35.5` °F). | Yes |
| `equipment_id = 10` | `Walk-in Refrigerator` (`reading_id` 74, 80: `36.5` °F, `35.0` °F). | Yes |

## 4. Reporting Caveats

- Closing `temperature_readings` (`reading_id` 73–80) occur after register `closed_at` (`14:00:00`), between `14:00:07` and `14:56:02`; never filter closing equipment checks by `reading_ts <= closed_at`.
- Each refrigerated unit (`equipment_id` 7, 8, 9, 10) logs 2 separate `temperature_readings` during closing; joining `temperature_readings` to daily `sanitation_checks` without deduplicating by `equipment_id` doubles `passed_sanitation_checks` from 2 to 4 per unit.
- Store-wide `receipts` (2,288 rows, `$28,790.46`) and `receipt_payments` (2,178 rows, `$30,667.29`) include non-cash tenders and 252 `online_orders` (`$2,015.50`); only cash tenders reconcile against `cash_expected`.