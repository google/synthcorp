# Opening and Closing Checklist — 2026-08-12 15:30:00

Operational window 2026-08-01 to 2026-08-12 across 2 `registers` (24 `register_sessions`, 24 `cash_drawer_counts`, 24 `register_reconciliations`), 15 `equipment` units, 98 `temperature_readings`, and 24 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One row in `register_sessions` bounded by `opened_at` and `closed_at` for a `business_date`. |
| Drawer Reconciliation | Matching `cash_counted` against `cash_expected` in `register_reconciliations` at shift close. |
| Sanitation Sign-off | Daily station check recorded in `sanitation_checks` (2 checks per `business_date`). |
| Cold-Holding Log | Equipment temperature capture in `temperature_readings` (`reading_id` 1–98). |

## 2. Metrics & Formulas

- **Drawer Over/Short** = `cash_counted` − `cash_expected`. On 2026-08-12, `register_id` 1 (`opened_by_employee_id` 13) recorded `150.64 − 153.64 = -3.0`; `register_id` 2 (`opened_by_employee_id` 6) recorded `195.04 − 196.54 = -1.5` (net store variance `-$4.50`).
- **Cold-Holding Compliance Rate** = `SUM(within_range) / COUNT(reading_id)` per `business_date`. On 2026-08-12 (`reading_id` 89–98), 8 of 10 readings were compliant (80.0%).
- **Temperature Threshold** = `temperature_f` ≤ 39.0°F evaluates to `within_range = 1`; readings at 44.5°F (`reading_id` 89) and 48.0°F (`reading_id` 90) evaluate to `0`.

## 3. Status & Equipment Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `within_range = 1` | `temperature_f` within safe cold-holding limits (36.0°F–39.0°F on 2026-08-12). | Yes |
| `within_range = 0` | Excursion above threshold (`equipment_id` 7 at 08:00:00 and 09:00:00). | No |
| `equipment_id = 7` | `Under-Counter Refrigerator 1` (4 readings on 2026-08-12: `reading_id` 89, 90, 96, 98). | Yes |
| `equipment_id = 8` | `Under-Counter Refrigerator 2` (2 readings: `reading_id` 91, 95). | Yes |
| `equipment_id = 9` | `Pastry Display Case` (2 readings: `reading_id` 92, 94). | Yes |
| `equipment_id = 10` | `Walk-in Refrigerator` (2 readings: `reading_id` 93, 97). | Yes |

## 4. Reporting Caveats

- Both registers (`register_id` 1 and 2) share identical session timestamps on 2026-08-12 (`opened_at = '2026-08-12 05:30:00'`, `closed_at = '2026-08-12 14:00:00'`).
- Post-close temperature logs (`reading_id` 91–98, recorded between `14:03:01` and `14:59:42`) occur after `closed_at` (`14:00:00`) but belong to the 2026-08-12 checklist.
- Joining `temperature_readings` to daily `sanitation_checks` by date repeats `passed_sanitation_checks = 2` and `failed_sanitation_checks = 0` across every reading row; do not sum across joined rows.