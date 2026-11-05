# Opening and Closing Checklist — 2026-08-03 15:30:00

Operational window 2026-08-01 to 2026-08-03: 6 `register_sessions` across 2 `registers`, 6 `register_reconciliations`, 24 `temperature_readings`, and 6 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` row bounded by `opened_at` and `closed_at` for a given `business_date`. |
| Drawer Reconciliation | Pairing of `cash_drawer_counts` (6 rows) and `register_reconciliations` (6 rows) at session close. |
| Closing Cold-Hold Check | Post-close `temperature_readings` taken after `14:00:00` across monitored refrigeration units (`equipment_id` IN (7, 8, 9, 10)). |
| Sanitation Sign-Off | Store-level `sanitation_checks` rows (2 checks per day, 6 total across 2026-08-01..2026-08-03) joined to closing equipment logs. |

## 2. Metrics & Verification Log (2026-08-03)

- **Register Over/Short** = `cash_counted` − `cash_expected`. On 2026-08-03 (`05:30:00` to `14:00:00`):
  - `register_id = 1` (`opened_by_employee_id = 6`): `cash_expected` = $292.53, `cash_counted` = $293.03, `over_short` = $0.50.
  - `register_id = 2` (`opened_by_employee_id = 13`): `cash_expected` = $250.05, `cash_counted` = $252.05, `over_short` = $2.00.
- **Cold-Hold Compliance** = `temperature_f` between 36.5°F and 39.5°F (`within_range = 1`). All 8 readings on 2026-08-03 (`reading_id` 17..24, `14:01:03` to `14:54:09`) passed:
  - `equipment_id = 7` (Under-Counter Refrigerator 1): `reading_id = 23` (`14:41:17`, 39.5°F), `reading_id = 24` (`14:54:09`, 38.0°F).
  - `equipment_id = 8` (Under-Counter Refrigerator 2): `reading_id = 21` (`14:01:03`, 37.5°F), `reading_id = 17` (`14:35:56`, 37.5°F).
  - `equipment_id = 9` (Pastry Display Case): `reading_id = 22` (`14:14:45`, 39.5°F), `reading_id = 19` (`14:41:18`, 36.5°F).
  - `equipment_id = 10` (Walk-in Refrigerator): `reading_id = 18` (`14:20:27`, 37.5°F), `reading_id = 20` (`14:33:55`, 37.5°F).

## 3. Status & Equipment Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` within safe operating threshold. | Yes (all 8 closing readings on 2026-08-03) |
| `passed_sanitation_checks = 2` | Daily station sanitation checks passed for the business date. | Yes (`failed_sanitation_checks = 0`) |
| `equipment_id` IN (7, 8, 9, 10) | Active cold-storage units out of 15 total `equipment` rows. | Yes |

## 4. Reporting Caveats

- Each of the 4 refrigeration units logs exactly 2 closing readings between `14:01:03` and `14:54:09` after `closed_at = '2026-08-03 14:00:00'`; deduplicate by `equipment_id` and `MAX(reading_ts)` for final state.
- `passed_sanitation_checks = 2` is a daily total repeated across each equipment reading row; do not sum across `reading_id` 17..24 or sanitation counts will inflate 8x.
- While 14 `employees` exist, only `opened_by_employee_id` (6 and 13) is captured on the checklist summary.