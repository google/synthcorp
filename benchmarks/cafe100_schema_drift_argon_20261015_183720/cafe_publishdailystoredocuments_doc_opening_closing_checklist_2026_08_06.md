# Opening and Closing Checklist — 2026-08-06 15:30:00

Operational window 2026-08-01 to 2026-08-06 across 2 `registers`, 12 `register_sessions`, 12 `register_reconciliations`, 15 `equipment` units, 48 `temperature_readings`, and 12 `sanitation_checks`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One row in `register_sessions` bounded by `opened_at` (05:30:00) and `closed_at` (14:00:00) per `business_date`. |
| Drawer Count | Physical verification recorded in `cash_drawer_counts` (12 rows) and reconciled in `register_reconciliations` (12 rows). |
| Cold-Chain Sign-Off | Post-close temperature verification in `temperature_readings` paired with station `sanitation_checks`. |

## 2. Metrics and Formulas

- **Register Over/Short** = `cash_counted - cash_expected` stored as `over_short`. For `business_date = '2026-08-06'`, Register 1 (`opened_by_employee_id = 6`) expected $271.88, counted $273.38 (`over_short = 1.5`); Register 2 (`opened_by_employee_id = 13`) expected $216.53, counted $214.53 (`over_short = -2.0`).
- **Daily Net Cash Variance** = `SUM(over_short)` across all `register_id` rows for a `business_date` (-$0.50 on 2026-08-06 on $488.41 expected and $487.91 counted).
- **Cooling Compliance** = `temperature_f` between 36.5 and 39.0 sets `within_range = 1` across the 4 monitored refrigeration units (`equipment_id` 7, 8, 9, 10).

## 3. Verification Logs (2026-08-06)

| Stored ID | Entity / Equipment Name | Metric / Timestamp | Status / Value | Counts as Compliant |
| --- | --- | --- | --- | --- |
| `register_id = 1` | Register 1 (`employee_id = 6`) | 05:30:00–14:00:00 | `over_short = 1.5` | Yes |
| `register_id = 2` | Register 2 (`employee_id = 13`) | 05:30:00–14:00:00 | `over_short = -2.0` | Yes |
| `equipment_id = 7` | Under-Counter Refrigerator 1 | `reading_id` 44 (37.5°F), 48 (37.0°F) | `within_range = 1` | Yes |
| `equipment_id = 8` | Under-Counter Refrigerator 2 | `reading_id` 42 (36.5°F), 45 (38.0°F) | `within_range = 1` | Yes |
| `equipment_id = 9` | Pastry Display Case | `reading_id` 41 (39.0°F), 46 (38.0°F) | `within_range = 1` | Yes |
| `equipment_id = 10` | Walk-in Refrigerator | `reading_id` 43 (38.0°F), 47 (37.5°F) | `within_range = 1` | Yes |

## 4. Reporting Caveats

- Closing `temperature_readings` (`reading_id` 41 to 48) are logged between 14:04:52 and 14:53:50, after register `closed_at` (14:00:00); join to sessions on `DATE(reading_ts) = business_date`, never on session timestamps.
- `passed_sanitation_checks = 2` and `failed_sanitation_checks = 0` are daily aggregates attached to each equipment row; do not sum them across multiple readings for the same `equipment_id` or daily counts will double-count the 12 total `sanitation_checks` rows.
- Only 4 of the 15 rows in `equipment` (`equipment_id` 7, 8, 9, 10) record `temperature_readings`.