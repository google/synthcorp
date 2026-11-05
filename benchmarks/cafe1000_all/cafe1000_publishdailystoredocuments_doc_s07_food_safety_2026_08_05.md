# Store s07 Food Safety Monitoring Log Reference

Operational window 2026-08-01 to 2026-08-05 across 20 stores; network logged 320 `temperature_readings` and 80 `sanitation_checks` through 2026-08-05 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated storage monitoring; safe operational threshold is ≤ 41.0°F. |
| Hot Holding | Heated storage monitoring; safe operational threshold is ≥ 135.0°F. |
| Out-of-Range Excursion | A `temperature_readings` record failing upper or lower thermal thresholds. |
| Sanitation Check | Routine sanitation task logged in `sanitation_checks` (80 records system-wide). |

## 2. Metric Formulas

- **Out-of-range temperature count** = `COUNT(*)` from `temperature_readings` where `is_out_of_range = 1` or temperature exceeds equipment limits. Network total = 3; Store 7 (`store_id` 7) = 0.
- **Sanitation check volume** = `COUNT(*)` from `sanitation_checks` by `store_id` and `check_date`.
- **Equipment coverage** = `COUNT(DISTINCT equipment_id)` evaluated in `temperature_readings` across the 120 total `equipment` rows.

## 3. Status and Classification Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation procedure executed and logged. | Yes |
| `PASS` | Temperature reading falls within safe boundaries. | Yes |
| `OUT_OF_RANGE` | Thermal deviation flagged; requires immediate corrective action. | Yes (as violation) |
| `MISSED` | Scheduled log interval lacked an entry. | No |

## 4. Reporting Caveats

- Store s07 logged zero out-of-range temperature readings; out-of-range events across the network are restricted to `store_id` 1 (1 count), `store_id` 2 (1 count), and `store_id` 8 (1 count).
- Daily food safety views span August 1–5: `view_food_safety_log_summary_2026_08_01` (2 rows), `_08_02` (1 row), `_08_03` (1 row), `_08_04` (3 rows), and `_08_05` (3 rows).
- Total system records stand at 320 rows in `temperature_readings` and 80 rows in `sanitation_checks`; queries joining `temperature_excursions` return 0 rows.
- Holding logs are partitioned across 32 total `storage_locations` supporting the 20 active stores.