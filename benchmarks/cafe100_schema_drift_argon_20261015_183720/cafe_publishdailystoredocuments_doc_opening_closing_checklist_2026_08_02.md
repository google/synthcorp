# Opening and Closing Checklist — 2026-08-02 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` row (4 total rows across 2026-08-01 to 2026-08-02) tracking drawer window from `opened_at` to `closed_at`. |
| Cash Reconciliation | Paired `cash_drawer_counts` (4 rows) and `register_reconciliations` (4 rows) verifying drawer balances at close. |
| Post-Close Verification | Temperature (`temperature_readings`, 16 rows) and sanitation (`sanitation_checks`, 4 rows) logs recorded after `14:00:00` register close. |

## 2. Metrics & Thresholds

- **Over/Short (`over_short`)** = `cash_counted` − `cash_expected`. For `business_date = '2026-08-02'`, `register_id = 1` recorded `-1.0` (`305.34` − `306.34`) and `register_id = 2` recorded `-3.0` (`95.18` − `98.18`), totaling `-4.0` across `400.52` counted cash.
- **Cold-Holding Range (`within_range = 1`)** = `temperature_f` between `35.0` and `39.5` °F across monitored refrigeration units.
- **Sanitation Sign-Off** = `passed_sanitation_checks` (`2` per unit) with `failed_sanitation_checks = 0`.

## 3. Register & Equipment Encodings

| Stored Value | Meaning | Counts Toward Checklist Sign-Off |
| --- | --- | --- |
| `register_id = 1` | Primary register (`opened_by_employee_id = 6`, `05:30:00`–`14:00:00`, `over_short = -1.0`). | Yes |
| `register_id = 2` | Secondary register (`opened_by_employee_id = 13`, `05:30:00`–`14:00:00`, `over_short = -3.0`). | Yes |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` (`reading_id` 10, 13; `37.5` °F, `37.0` °F). | Yes |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` (`reading_id` 11, 14; `39.0` °F, `36.5` °F). | Yes |
| `equipment_id = 9` | `Pastry Display Case` (`reading_id` 12, 15; `38.0` °F, `35.0` °F). | Yes |
| `equipment_id = 10` | `Walk-in Refrigerator` (`reading_id` 9, 16; `38.5` °F, `39.5` °F). | Yes |
| `within_range = 1` | Temperature reading passes cold-holding verification (8 of 8 logs on 2026-08-02). | Yes |

## 4. Reporting Caveats

- Only 4 refrigeration units (`equipment_id` IN (7, 8, 9, 10)) out of 15 `equipment` rows log to `temperature_readings`.
- Each monitored unit records 2 post-close `temperature_readings` rows (`reading_id` 9–16 between `14:01:14` and `14:57:58` on 2026-08-02). Joining `temperature_readings` to `sanitation_checks` (4 total rows across 2026-08-01 to 2026-08-02) on `equipment_id` duplicates `passed_sanitation_checks = 2` per reading; aggregate `MAX(passed_sanitation_checks)` by `equipment_id` and date.
- `registers` holds 2 active units; `register_sessions`, `cash_drawer_counts`, and `register_reconciliations` each hold 4 rows (1 per register per day across 2026-08-01 and 2026-08-02).