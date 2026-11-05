# Store Food Safety Log Summary: Refrigeration, Hot Holding & Sanitation

Operational log reference for temperature monitoring and completed sanitation checks across retail store units through 2026-08-11 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Temperature Log | Scheduled reading recorded in `temperature_readings` for refrigeration or hot holding units. |
| Out of Range | Reading exceeding critical control limits: refrigeration (>41°F) or hot holding (<135°F). |
| Sanitation Check | Documented checklist cycle stored in `sanitation_checks` verifying surface and equipment sanitation. |
| Inspection Finding | Documented violation item recorded in `inspection_findings` following formal audit. |

## 2. Bespoke Metrics & Thresholds

- **Out of Range Count** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` (or reading outside limits). Store s06 / store_id 1 logged `out_of_range_count = 1` out of 704 network readings.
- **Sanitation Completion Rate** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'COMPLETED'` ÷ scheduled checks. Network total is 176 completed checks.
- **Health Inspection Score Threshold** = MIN(`health_inspections.score`); 1 health inspection logged on 2026-08-10 with 3 inspection findings on 2026-08-11.

## 3. Status Encodings

| Stored value | Meaning | Counts in Food Safety Summary |
| --- | --- | --- |
| `COMPLETED` | Sanitation check performed and signed off. 176 rows in `sanitation_checks`. | Yes |
| `PASS` | Temperature reading within operational tolerance boundaries. | Yes |
| `FAIL` | Temperature excursion recorded (`out_of_range_count = 1` for store_id 1). | Yes |
| `PENDING` | Scheduled check or inspection finding awaiting corrective remediation. | No |

## 4. Reporting Caveats

- `view_food_safety_log_summary_2026_08_07` has 0 rows; daily pipeline generation for 2026-08-07 must be backfilled or queried directly from base tables.
- Daily food safety views range between 1 and 4 summary rows per day across active store monitors.
- Equipment temperature readings span 704 records between 2026-08-01 and 2026-08-11; table joins must filter on `store_id` to separate local unit telemetry.
- Inspection finding records post-date inspection logs by 24 hours (`health_inspections` on 2026-08-10, `inspection_findings` on 2026-08-11).