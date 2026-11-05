# Store s02 Food Safety Log Summary

## Terminology

| Term | Definition |
| --- | --- |
| Temperature Reading | Logged observation in `temperature_readings` tracking refrigeration or hot holding storage. |
| Sanitation Check | Periodic hygiene verification audit recorded in `sanitation_checks`. |
| Out-of-Range Reading | Temperature reading exceeding refrigerated safe limits or falling below hot-holding minimums. |

## Bespoke Metrics & Thresholds

- **Store Out-of-Range Incident Total** = COUNT(`reading_id`) WHERE `store_id = 2` AND `is_out_of_range = 1`; equals 1 across 640 total system records.
- **Completed Sanitation Rate** = COUNT(`check_id`) WHERE `store_id = 2` AND `status = 'COMPLETED'` ÷ total scheduled checks; draws from 160 chain records (2026-08-01 to 2026-08-10).
- **Out-of-Range Peer Ratio** = Store out-of-range count ÷ total out-of-range readings across stores 2, 5, 6, and 8 (1 ÷ 4 = 0.25).

## Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation check executed and verified in `sanitation_checks`. | Yes |
| `IN_RANGE` | Temperature within refrigeration (≤41°F) or hot holding (≥135°F) limits. | Yes |
| `OUT_OF_RANGE` | Temperature breach requiring corrective action; 1 count recorded for store 2. | No |

## Reporting Caveats

- Out-of-range counts for the reporting window are strictly tied to store 2 (1), store 5 (1), store 6 (1), and store 8 (1), totaling 4 flagged readings in `view_food_safety_log_summary_2026_08_10`.
- Daily safety log rollups show 0 rows for `view_food_safety_log_summary_2026_08_07`; exclude 2026-08-07 from consecutive audit queries.
- A single chain health inspection occurred on 2026-08-10 10:00:00 with 3 records in `inspection_findings`.
- All operational sanitation logs represent 160 total rows generated between 2026-08-01 and 2026-08-10 15:30:00.