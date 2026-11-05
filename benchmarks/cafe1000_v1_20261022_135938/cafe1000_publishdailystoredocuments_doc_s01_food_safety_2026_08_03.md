# Food Safety & Sanitation Monitoring Reference

Network food safety logs cover 192 rows in `temperature_readings` and 48 rows in `sanitation_checks` between 2026-08-01 and 2026-08-03.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold holding log | Record in `temperature_readings` monitoring active refrigeration units. |
| Hot holding log | Record in `temperature_readings` confirming safe internal product staging. |
| Sanitation check | Completed operational log in `sanitation_checks` confirming cleaning execution. |
| Out of range count | Tally of log entries breaching defined safe temperature thresholds. |

## 2. Metrics

- **Temperature excursion volume** = `COUNT(reading_id)` WHERE `is_out_of_range = 1` in `temperature_readings`; network logged 1 total excursion at `store_id = 8` (`out_of_range_count = 1`).
- **Sanitation check completion** = `COUNT(check_id)` in `sanitation_checks`; exactly 48 checks completed across all stores for 2026-08-01 through 2026-08-03.
- **Store s01 compliance rate** = `SUM(CASE WHEN is_out_of_range = 0 THEN 1 ELSE 0 END) / COUNT(*)` from `temperature_readings`; store `s01` logged zero excursions.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `0` | Reading within safe refrigeration or hot holding limit in `temperature_readings`. | Yes |
| `1` | Reading out of range in `temperature_readings`; 1 occurrence observed (`store_id = 8`). | No |
| `COMPLETED` | Fully executed sanitation checklist verification in `sanitation_checks` (48 rows). | Yes |

## 4. Reporting Caveats

- Out-of-range logs isolate to `store_id = 8` (`out_of_range_count = 1`); store `s01` holds 0 out-of-range temperature events.
- All 48 rows in `sanitation_checks` represent completed checks; unperformed checks do not write failure rows.
- Daily food safety views split into `view_food_safety_log_summary_2026_08_01` (2 rows), `view_food_safety_log_summary_2026_08_02` (1 row), and `view_food_safety_log_summary_2026_08_03` (1 row).