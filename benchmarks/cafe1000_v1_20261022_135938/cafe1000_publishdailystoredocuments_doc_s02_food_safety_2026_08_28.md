# Store s02 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration unit temperature monitoring recorded in `temperature_readings` (target ≤ 41°F). |
| Hot Holding | Heated holding unit monitoring recorded in `temperature_readings` (target ≥ 135°F). |
| Sanitation Check | Periodic station sanitization routine recorded in `sanitation_checks` (448 total system records). |
| Excursion | Out-of-range temperature event requiring immediate corrective mitigation. |

## 2. Metrics and Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` (Store 2: 1 out-of-range event; Store 6: 1 out-of-range event; 1,793 total readings).
- **Sanitation Completion Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` ÷ COUNT(`check_id`) scheduled across 2026-08-01 to 2026-08-28.
- **Refrigeration Limit** = `temperature_f` ≤ 41.0°F evaluated on `temperature_readings`.
- **Hot Holding Limit** = `temperature_f` ≥ 135.0°F evaluated on `temperature_readings`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `PASS` | Temperature reading within certified limits. | Yes |
| `FAIL` | Reading exceeds safe operational boundary (store 2: 1; store 6: 1). | No |
| `COMPLETED` | Sanitation procedure executed and logged in `sanitation_checks`. | Yes |
| `MISSED` | Mandatory sanitation log omitted during shift window. | No |

## 4. Reporting Caveats

- Systemwide `temperature_readings` totals 1,793 records; exactly 1 reading is out of range for `store_id = 2` and 1 for `store_id = 6`.
- `sanitation_checks` covers 448 rows executed across the operational window 2026-08-01 through 2026-08-28.
- Pre-aggregated mart table `ops_mart_food_safety_daily` covers 189 rows spanning 2026-08-12 to 2026-08-27.
- External compliance history includes 1 network inspection in `health_inspections` on 2026-08-10 with 3 items in `inspection_findings` on 2026-08-11.