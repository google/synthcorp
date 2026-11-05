# Equipment Maintenance and Calibration Manual

Snapshot as of `2026-08-01 04:00:00`: 15 registered assets in `equipment` (commissioned `2026-05-03`) managed across 4 `service_vendors`, 4 `storage_locations`, and 14 `employees`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Registered Asset | One of the 15 rows in `equipment` (espresso machines, espresso grinders, batch brewers, coffee roaster, walk-in cooler, under-counter refrigeration, water filtration system). |
| Assigned Vendor | The primary contractor among the 4 `service_vendors` mapped to an `equipment` row via `service_vendor_id`. |
| Calibration Check | Daily espresso grinder dial-in logged in `grinder_calibrations` before opening shifts (`shift_templates` starting `05:30` to `06:00`). |
| Emergency Breakdown | Unexpected asset failure logged first in `incident_reports`, which triggers a reactive dispatch in `maintenance_work_orders`. |
| Cartridge Swap | Scheduled filtration replacement recorded in `water_filter_changes`. |

## 2. Maintenance Metrics & Thresholds

- **Calibration Compliance Rate** = `COUNT(DISTINCT equipment_id)` in `grinder_calibrations` per business day ÷ total espresso grinders in `equipment`.
- **Burr Replacement Trigger** = Evaluated when `grinder_calibrations` shows extraction time drift outside target with burr setting adjustments exceeding 3 steps inward, or when cumulative throughput reaches vendor limits; dispatches a `maintenance_work_orders` row.
- **Filter Exhaustion Interval** = `CURRENT_DATE - MAX(change_date)` in `water_filter_changes` (or `2026-05-03` baseline installation date in `equipment` when `water_filter_changes` has 0 rows).
- **Vendor Dispatch Cost** = `SUM(total_cost)` in `maintenance_work_orders` grouped by `service_vendor_id` and reconciled against the 4 `budget_lines` ($36,100.00 total budget; $9,025.00 average per line).

## 3. Operational Log State

| Table | Stored Row Count | Operational Window | Counts as Active Maintenance |
| --- | --- | --- | --- |
| `equipment` | 15 rows | `2026-05-03` to `2026-05-03` | Yes (Baseline asset registry) |
| `service_vendors` | 4 rows | Active directory | Yes (Approved dispatch pool) |
| `grinder_calibrations` | 0 rows | None as of `2026-08-01` | No |
| `water_filter_changes` | 0 rows | None as of `2026-08-01` | No |
| `maintenance_work_orders` | 0 rows | None as of `2026-08-01` | No |
| `incident_reports` | 0 rows | None as of `2026-08-01` | No |

## 4. Reporting Caveats

- Because `water_filter_changes`, `maintenance_work_orders`, `grinder_calibrations`, and `incident_reports` all contain 0 rows as of `2026-08-01 04:00:00`, age and service-interval queries must use `COALESCE` with the `equipment` baseline date (`2026-05-03`).
- Use `LEFT JOIN` from `equipment` (15 rows) to operational logs; an `INNER JOIN` will return 0 rows.
- Cold-chain monitoring (`temperature_readings`: 0 rows) and cleaning (`sanitation_checks`: 0 rows) are tracked separately from `maintenance_work_orders`.
- Replacement parts bought directly from the 6 `suppliers` via `purchase_orders` (2 rows, $1,111.80) and `purchase_order_lines` (9 rows, $55.15) do not auto-populate `maintenance_work_orders`.