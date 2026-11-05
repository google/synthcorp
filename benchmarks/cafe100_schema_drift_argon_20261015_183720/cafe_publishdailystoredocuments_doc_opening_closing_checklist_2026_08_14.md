# Opening and Closing Checklist — 2026-08-14 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` row (28 total, 2026-08-01 to 2026-08-14) paired 1:1 with `cash_drawer_counts` (28 rows) and `register_reconciliations` (28 rows) across 2 `registers`. |
| Closing Sanitation Window | Post-close inspection interval following `closed_at` (`14:00:00`), uniting `temperature_readings` (114 rows) and `sanitation_checks` (28 rows). |
| Refrigeration Unit | Monitored cold storage in `equipment` (15 total rows): `Under-Counter Refrigerator 1` (`equipment_id = 7`), `Under-Counter Refrigerator 2` (`8`), `Pastry Display Case` (`9`), and `Walk-in Refrigerator` (`10`). |

## 2. Metrics & Formulas

- **Drawer Over/Short** = `cash_counted - cash_expected`. On 2026-08-14, `register_id = 1` (opened by `opened_by_employee_id = 13`) posted `160.99 - 161.49 = -0.5`, and `register_id = 2` (opened by `opened_by_employee_id = 6`) posted `335.79 - 337.79 = -2.0`.
- **Store Daily Cash Variance** = `SUM(over_short)` grouped by `business_date`. For `2026-08-14`, net variance is `-2.50` (`496.78` counted vs. `499.28` expected).
- **Cold-Holding Compliance** = `temperature_f` between `35.5` and `39.0` yields `within_range = 1`. All 8 closing readings (`reading_id` `107` to `114`, `14:10:36` to `14:57:10`) met this threshold.

## 3. Verification Encodings

| Field / Stored Value | Meaning | Counts Toward Sign-Off |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` inside safe operating bounds (8 of 8 closing readings on 2026-08-14). | Yes |
| `passed_sanitation_checks = 2` | Both daily station sanitation checks verified for the `equipment_id` on `business_date`. | Yes |
| `failed_sanitation_checks = 0` | Zero failed station checks recorded for the unit on `business_date`. | Yes |

## 4. 2026-08-14 Closing Verification Summary

| Entity | Identifier | Window / Timestamp | Recorded Metrics |
| --- | --- | --- | --- |
| Register 1 | `register_id = 1` | `05:30:00`–`14:00:00` | `cash_expected`: 161.49, `cash_counted`: 160.99, `over_short`: -0.5 |
| Register 2 | `register_id = 2` | `05:30:00`–`14:00:00` | `cash_expected`: 337.79, `cash_counted`: 335.79, `over_short`: -2.0 |
| Under-Counter Refrigerator 1 | `equipment_id = 7` | `14:24:08`, `14:45:17` | Readings `108` (`39.0`°F), `113` (`35.5`°F) |
| Under-Counter Refrigerator 2 | `equipment_id = 8` | `14:47:04`, `14:57:10` | Readings `112` (`38.5`°F), `110` (`39.0`°F) |
| Pastry Display Case | `equipment_id = 9` | `14:28:36`, `14:39:20` | Readings `107` (`37.0`°F), `114` (`39.0`°F) |
| Walk-in Refrigerator | `equipment_id = 10` | `14:10:36`, `14:15:30` | Readings `109` (`36.0`°F), `111` (`37.5`°F) |

## 5. Reporting Caveats

- Each of the 4 refrigeration units logs 2 closing temperature readings on `2026-08-14` (`reading_id` `107`–`114`); joining `temperature_readings` to daily `sanitation_checks` repeats `passed_sanitation_checks = 2` across both rows per unit. Deduplicate by `equipment_id` and `DATE(reading_ts)` before summing check counts.
- `reading_id` is not strictly chronological (`reading_id = 110` at `14:57:10` precedes `reading_id = 112` at `14:47:04`); always order by `reading_ts`.