# Opening and Closing Checklist — 2026-08-13 15:30:00

Document type: `opening and closing checklist`. Operational window: 2026-08-01 to 2026-08-13 (`register_sessions`: 26 rows, `cash_drawer_counts`: 26 rows, `register_reconciliations`: 26 rows, `sanitation_checks`: 26 rows, `temperature_readings`: 106 rows).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` row per register (`registers`: 2 rows) per `business_date`; opened at `05:30:00` and closed at `14:00:00`. |
| Drawer Reconciliation | Matches `cash_drawer_counts` and `register_reconciliations` to verify `cash_counted` against `cash_expected`. |
| Closing Cooling Log | Post-close `temperature_readings` logged between `14:00:00` and `15:30:00` across 4 refrigeration units (`equipment_id` IN (7, 8, 9, 10) out of 15 `equipment` rows). |
| Station Sign-off | Daily `sanitation_checks` rows paired with post-close equipment temperature verifications. |

## 2. Metrics & Formulas

- **Drawer Over/Short (`over_short`)** = `cash_counted - cash_expected`. For `business_date = '2026-08-13'`, Register 1 (`opened_by_employee_id = 6`) recorded `219.65 - 222.65 = -3.0`; Register 2 (`opened_by_employee_id = 13`) recorded `164.33 - 162.33 = 2.0`.
- **Net Daily Cash Variance** = `SUM(over_short)` across all `registers` for a `business_date`. On `2026-08-13`, net variance is `-1.00` (`383.98` counted vs. `384.98` expected).
- **Cooling Compliance Threshold** = `temperature_f <= 40.0` sets `within_range = 1`. On `2026-08-13`, 8 closing readings (`reading_id` 99 through 106, `14:01:55` to `14:49:08`) spanned `35.5`°F to `40.0`°F (100% `within_range = 1`).
- **Sanitation Pass Rate** = `passed_sanitation_checks / (passed_sanitation_checks + failed_sanitation_checks)`. All 4 monitored units (`Under-Counter Refrigerator 1`, `Under-Counter Refrigerator 2`, `Pastry Display Case`, `Walk-in Refrigerator`) logged `2` passed and `0` failed checks on `2026-08-13`.

## 3. Encodings & Identifiers

| Column | Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- | --- |
| `within_range` | `1` | `temperature_f` within safe threshold (`<= 40.0`°F). | Yes |
| `within_range` | `0` | Out-of-range temperature reading. | No |
| `register_id` | `1`, `2` | Active POS registers (`registers`: 2 rows). | Yes |
| `equipment_id` | `7`, `8`, `9`, `10` | Refrigerated units requiring closing temp logs. | Yes |

## 4. Reporting Caveats

- Closing `temperature_readings` (`reading_ts` `14:01:55` to `14:49:08`) occur after `register_sessions.closed_at` (`14:00:00`); join on `DATE(reading_ts) = business_date`, never on session timestamps.
- Each monitored refrigeration unit logs 2 post-close `temperature_readings` on `2026-08-13` (`reading_id` 99–106). Joining `sanitation_checks` (2 rows per day across the 13-day window, 26 rows total) to `temperature_readings` without deduplicating inflates `passed_sanitation_checks` by 2x per unit.