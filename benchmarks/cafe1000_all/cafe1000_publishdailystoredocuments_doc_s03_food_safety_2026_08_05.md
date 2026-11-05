# Store s03 Food Safety Log Reference

Operational monitoring window: 2026-08-01 through 2026-08-05 across 20 stores, covering 320 `temperature_readings` and 80 `sanitation_checks` records.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigeration equipment log targeting safe chilling in `temperature_readings`. |
| Hot Holding | Warming equipment monitoring record in `temperature_readings`. |
| Sanitation Check | Daily facility hygiene and sanitization log in `sanitation_checks`. |
| Excursion | Temperature measurement recorded outside defined equipment tolerances. |

## 2. Metric Formulas and Thresholds

- **Store Out-of-Range Rate** = COUNT(`reading_id`) WHERE `is_out_of_range = TRUE` ÷ COUNT(`reading_id`). Store s03 logged 0 out-of-range readings.
- **Estate Excursion Total** = SUM(`out_of_range_count`) across network stores: store_id 1 (1 reading), store_id 2 (1 reading), and store_id 8 (1 reading), totaling 3 network excursions.
- **Sanitation Check Compliance** = COUNT(`check_id`) WHERE `status = 'completed'` ÷ scheduled checks. System records 80 completed checks network-wide.

## 3. Status Encodings

| Stored value | Meaning | Counts as compliant |
| --- | --- | --- |
| `completed` | Sanitation inspection finished and logged. 80 rows network-wide. | Yes |
| `in_range` | Temperature reading within equipment threshold limits. | Yes |
| `out_of_range` | Temperature excursion logged (store_id 1: 1, store_id 2: 1, store_id 8: 1). | No |

## 4. Reporting Caveats

- Store s03 had zero out-of-range temperature readings; all 3 estate excursions were confined to store_id 1, store_id 2, and store_id 8.
- The `temperature_excursions` table contains 0 rows; all excursion analysis must query `temperature_readings` directly.
- The reporting window covers 2026-08-01 to 2026-08-05; `sanitation_checks` contains exactly 80 completed entries across this period.