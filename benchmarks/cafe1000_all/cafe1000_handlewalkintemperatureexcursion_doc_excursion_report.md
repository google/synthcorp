# Store s06 Walk-In Temperature Excursion Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Excursion | Storage temperature in `iot_readings` or `temperature_readings` exceeding the mandatory 41.0°F ceiling. |
| Dairy Disposal | Immediate condemnation and dump of refrigerated dairy inventory into `waste_log`. |
| Technician Response | Maintenance remediation dispatched via `maintenance_work_orders` to contracted `service_vendors`. |
| Food Safety Incident | Regulated event logged under `incident_reports` and tracked in `ops_mart_food_safety_daily`. |

## 2. Metric Formulas and Operational Thresholds

- **Excursion Peak** = MAX(`temperature_readings.temp_f`) WHERE `store_id = 's06'`; peaked at 48.0°F during the failure window.
- **Out-of-Range Duration** = MAX(`reading_time`) − MIN(`reading_time`) WHERE `temp_f` > 41.0°F across contiguous `iot_readings`.
- **Dairy Waste Value** = SUM(`waste_log.cost_amount`) WHERE `store_id = 's06'` AND `reason_code = 'SPOILAGE_TEMP'`.
- **Mean Time to Repair (MTTR)** = `maintenance_work_orders.completed_at` − `maintenance_work_orders.created_at`.

## 3. Status Encodings

| Stored value | Meaning | Condemns Dairy Inventory |
| --- | --- | --- |
| `TEMP_HIGH_CRIT` | Walk-in temp exceeded 45°F (peaked at 48°F); trigger emergency service. | Yes |
| `INVENTORY_CONDEMNED` | Product safe-disposal executed; rows posted to `waste_log`. | Yes |
| `VENDOR_DISPATCHED` | Field technician on-site from `service_vendors` (4 vendors in system). | No |
| `SYSTEM_NORMAL` | Cooling restored; ambient chamber reads <= 40.0°F. | No |

## 4. Reporting Caveats

- Table `temperature_excursions` contains 0 rows; excursion analyses must query `temperature_readings` (1,217 rows) or `iot_alerts` (36 rows).
- Inventory write-offs from the excursion reside in `waste_log` (68 total rows chain-wide), not `inventory_movements` or POS voids.
- The equipment repair is recorded under `maintenance_work_orders` (3 system rows chain-wide), not general store tasks.
- Store s06 operational registers (`pos_s06_tickets`, 1,531 rows, $16,577.62) remained open; coffee operations substituted non-refrigerated inventory during down-hours.