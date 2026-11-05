# Walk-In Refrigerator Temperature Excursion & Food Safety Disposal Report

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | Equipment reading peaking at `48.0` F (`temperature_readings.within_range = 0`) across 90 `temperature_readings` rows, with root cause and corrective action logged in `incident_reports` (4 total rows). |
| Affected Dairy Ingredients | Chilled items belonging to `'dairy'` or `'plant milks'` in `ingredients` (40 total rows) requiring food safety disposal during a refrigerator excursion. |
| Excursion Disposal | Mandatory write-off posted at `2026-08-12 08:00:00` simultaneously to `waste_log` (48 total rows) and `stock_movements` (1,036 total rows). |

## 2. Metrics & Thresholds

- **Excursion Disposal Volume** = `SUM(waste_log.quantity)` WHERE `waste_reason = 'temperature excursion'` AND `waste_ts = '2026-08-12 08:00:00'`. Equals `42.0` total units across 4 rows (`waste_id` 45 to 48).
- **Excursion Cost Loss** = `SUM(waste_log.cost_value)` WHERE `waste_reason = 'temperature excursion'` AND `waste_ts = '2026-08-12 08:00:00'`. Equals `$68.10` (`$40.50` across `'dairy'`, `$27.60` across `'plant milks'`).
- **Peak Excursion Threshold** = `MAX(temperature_readings.temperature_f)` WHERE `within_range = 0`. Peaked at `48.0` F on `2026-08-12`.

## 3. Encodings & Disposed Inventory (`2026-08-12 08:00:00`)

| Table / Column | Stored Value | Meaning | Counts in Excursion Loss |
| --- | --- | --- | --- |
| `temperature_readings.within_range` | `0` | Out-of-range temperature reading (peaked at `48.0` F) | Trigger condition |
| `waste_log.waste_reason` | `'temperature excursion'` | Spoilage due to equipment temperature failure | Yes |
| `stock_movements.movement_type` | `'waste'` | Inventory deduction matching `waste_log` disposal | Yes |
| `ingredients.category` | `'dairy'` | Whole Milk (`ingredient_id = 8`, `waste_id = 47`, qty `15.0`, cost `$22.50`) and Skim Milk (`ingredient_id = 7`, `waste_id = 48`, qty `15.0`, cost `$18.00`) | Yes |
| `ingredients.category` | `'plant milks'` | Soy Milk (`ingredient_id = 5`, `waste_id = 45`, qty `6.0`, cost `$11.10`) and Oat Milk (`ingredient_id = 4`, `waste_id = 46`, qty `6.0`, cost `$16.50`) | Yes |

## 4. Reporting Caveats

- Queries filtering for affected dairy disposal must include both `ingredient_category IN ('dairy', 'plant milks')` to capture all 4 disposed items (`waste_id` 45, 46, 47, 48).
- Each `waste_log` row with `waste_reason = 'temperature excursion'` has a paired `stock_movements` row with `movement_type = 'waste'`; do not sum quantities across both tables.
- Physical `stock_counts` (40 rows) and `weekly_inventory_variance` (40 rows) were last recorded on `2026-08-07` and exclude the `2026-08-12 08:00:00` disposal.
- `journal_entries` (79 rows) only cover `2026-08-01` through `2026-08-11`; the `$68.10` write-off on `2026-08-12` is not yet posted to `journal_lines`.