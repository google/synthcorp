# Store s08 Food Safety Log Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated unit temperature logged in `temperature_readings`; target threshold is ≤ 41°F. |
| Hot Holding | Heated storage temperature logged in `temperature_readings`; target threshold is ≥ 135°F. |
| Sanitation Check | Station cleanliness inspection recorded in `sanitation_checks` (384 chain-wide rows, 2026-08-01 to 2026-08-24). |
| Excursion | Logged reading outside prescribed hold limits; flags corrective action workflow. |

## 2. Bespoke Metrics & Formulas

- **Out-of-Range Count** = `COUNT(reading_id)` WHERE `store_id = 3` AND (`temperature` > 41.0 FOR cold holding OR `temperature` < 135.0 FOR hot holding); evaluates to 1 out-of-range incident.
- **Sanitation Completion Rate** = `COUNT(check_id)` WHERE `status = 'COMPLETED'` ÷ `COUNT(check_id)` scheduled per daypart.
- **Inspection Finding Count** = `COUNT(finding_id)` from `inspection_findings` (3 chain-wide rows logged 2026-08-11 following inspection on 2026-08-10).

## 3. Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and logged within shift window. | Yes |
| `MISSED` | Scheduled sanitation check omitted by store personnel. | No |
| `IN_RANGE` | Equipment reading within certified food safety limits. | Yes |
| `OUT_OF_RANGE` | Holding unit failed temperature boundary check. | No |

## 4. Reporting Caveats

- Store s08 (`store_id = 3`) accounts for exactly 1 out-of-range event across all 1,537 system `temperature_readings`.
- Chain sanitation verification covers 384 records logged between 2026-08-01 and 2026-08-24.
- Official inspection data reflects 1 health inspection on 2026-08-10 10:00:00 with 3 logged findings on 2026-08-11.
- `ops_mart_food_safety_daily` aggregates 140 rows spanning 2026-08-12 through 2026-08-23; prior dates must be queried directly from `temperature_readings` and `sanitation_checks`.