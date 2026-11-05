# Opening and Closing Checklist — 2026-08-04 (15:30:00)

Operational Window: `2026-08-01` to `2026-08-04`. Covers 2 `registers` (8 `register_sessions`, 8 `cash_drawer_counts`, 8 `register_reconciliations`), 15 `equipment` units, 32 `temperature_readings`, and 8 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` row linking `opened_at` (`05:30:00`), `closed_at` (`14:00:00`), and `opened_by_employee_id`. |
| Drawer Reconciliation | Pairing of `cash_drawer_counts` and `register_reconciliations` to evaluate `cash_counted` against `cash_expected`. |
| Closing Cooling Log | Post-close `temperature_readings` (`reading_ts` after `14:00:00`) paired with `sanitation_checks` sign-offs. |

## 2. Metrics & Formulas

- **Cash Over/Short (`over_short`)** = `cash_counted` − `cash_expected`. For `2026-08-04`, Register 1 (`opened_by_employee_id = 13`) recorded `280.29 - 278.79 = 1.5`; Register 2 (`opened_by_employee_id = 6`) recorded `202.66 - 203.16 = -0.5`.
- **Net Daily Cash Variance** = `SUM(over_short)` across all `registers` for a `business_date`. On `2026-08-04`, net variance is `1.00` (`482.95` counted vs `481.95` expected).
- **Cooling Compliance Threshold** = `temperature_f` ≤ `40.0` sets `within_range = 1`. On `2026-08-04` (`reading_id` 25 to 32), readings spanned `35.0`°F to `40.0`°F (100% `within_range = 1`).

## 3. Register & Equipment Sign-Offs (2026-08-04)

| Entity / ID | Stored Value / Window | Key Metrics | Counts as Compliant |
| --- | --- | --- | --- |
| `register_id = 1` | `05:30:00`–`14:00:00` (Emp `13`) | Expected: `278.79`, Counted: `280.29`, `over_short`: `1.5` | Yes |
| `register_id = 2` | `05:30:00`–`14:00:00` (Emp `6`) | Expected: `203.16`, Counted: `202.66`, `over_short`: `-0.5` | Yes |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` | Readings `28`, `29` (`35.0`°F, `37.5`°F); `within_range = 1` | Yes (`2` passed, `0` failed) |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` | Readings `26`, `30` (`39.0`°F, `36.5`°F); `within_range = 1` | Yes (`2` passed, `0` failed) |
| `equipment_id = 9` | `Pastry Display Case` | Readings `27`, `31` (`38.5`°F, `40.0`°F); `within_range = 1` | Yes (`2` passed, `0` failed) |
| `equipment_id = 10` | `Walk-in Refrigerator` | Readings `25`, `32` (`37.5`°F, `38.0`°F); `within_range = 1` | Yes (`2` passed, `0` failed) |

## 4. Reporting Caveats

- Joining `temperature_readings` directly to `sanitation_checks` on `equipment_id` and `DATE(reading_ts)` fans out: each unit logs 2 closing temperature readings (`reading_id` 25–32 between `14:10:45` and `14:53:23`) against 2 daily sanitation checks (`8` total rows across 4 days), repeating `passed_sanitation_checks = 2` and `failed_sanitation_checks = 0` on both reading rows.
- Only 4 of the 15 `equipment` rows (`equipment_id` 7, 8, 9, 10) record `temperature_readings`.
- Register closing occurs at `14:00:00`; sanitation and cooling verifications occur post-close (`14:10:45`–`14:53:23`) before checklist publication at `15:30:00`.