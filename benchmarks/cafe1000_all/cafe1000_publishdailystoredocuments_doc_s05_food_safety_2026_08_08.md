# Store Food Safety Log Summary: s05 & Network Audit

Food safety monitoring covering refrigeration, hot holding, and sanitation checks across operating stores through simulation timestamp 2026-08-08 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Refrigerated equipment storing perishable inventory; must remain at or below 41°F. |
| Hot Holding | Heated storage maintaining prepared food products; must remain at or above 135°F. |
| Excursion | A `temperature_readings` record with a measured value outside defined safe range thresholds. |
| Sanitation Check | Routine audit logged in `sanitation_checks` verifying cleanliness and sanitization compliance. |

## 2. Bespoke Metrics & Thresholds

- **Cold Holding Violation**: `temperature_readings.temperature_f` > 41.0 for equipment assigned to cold holding.
- **Hot Holding Violation**: `temperature_readings.temperature_f` < 135.0 for equipment assigned to hot holding.
- **Out-of-Range Reading Rate**: COUNT(out_of_range `temperature_readings`) ÷ COUNT(`temperature_readings`). Network total records = 512.
- **Sanitation Completion Total**: Total completed check records in `sanitation_checks` (database row count = 128, spanning 2026-08-01 to 2026-08-08).

## 3. Monitoring Encodings & Out-of-Range Distribution

| Store Identifier | Stored `store_id` | Out-of-Range Count | Excursion Breach Status |
| --- | --- | --- | --- |
| s01 | `1` | 1 | Logged excursion breach |
| s08 | `8` | 1 | Logged excursion breach |
| s05 | `5` | 0 | Compliant (within temperature bounds) |

*Total temperature readings across all locations: 512 rows. Total out-of-range readings network-wide: 2.*

## 4. Reporting Caveats

- Store s05 has 0 out-of-range temperature readings; the 2 recorded excursions in the network belong exclusively to `store_id` 1 (1 count) and `store_id` 8 (1 count).
- Across the chain, `sanitation_checks` contains exactly 128 completed rows between 2026-08-01 and 2026-08-08.
- Dedicated excursion tables `temperature_excursions` and `corrective_actions` contain 0 rows; all excursion tracking must be derived directly from `temperature_readings` or daily views.
- Daily reporting view `view_food_safety_log_summary_2026_08_07` has 0 rows, while 2026-08-08 has 2 summary rows.