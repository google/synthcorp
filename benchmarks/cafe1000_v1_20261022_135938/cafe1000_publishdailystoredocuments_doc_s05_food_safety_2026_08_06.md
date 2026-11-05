# Store s05 Food Safety Log Reference

## Terminology

| Term | Definition |
| --- | --- |
| Refrigeration Check | Cold holding log captured in `temperature_readings` for cooling units. |
| Hot Holding Check | Heated storage monitoring captured in `temperature_readings`. |
| Sanitation Check | Scheduled store sanitization verification logged in `sanitation_checks`. |
| Out of Range | Temperature reading failing defined safety thresholds for food holding. |

## Metrics & Thresholds

- **Refrigeration Safe Range**: `temperature_readings.temp_f` must be ≤ 41.0°F for cold storage units.
- **Hot Holding Safe Range**: `temperature_readings.temp_f` must be ≥ 135.0°F for hot food holding units.
- **Out-of-Range Count**: COUNT(`reading_id`) where `temp_f` breaches threshold. Chain totals: store 3 = 1, store 7 = 1, store 8 = 1, store 5 = 0.
- **Completed Sanitation Checks**: COUNT(`check_id`) in `sanitation_checks`; 96 total records logged chain-wide.

## Status Encodings

| Stored Value | Meaning | Counts Toward Compliance |
| --- | --- | --- |
| `COMPLETED` | Sanitation procedure executed and recorded. | Yes |
| `PASS` | Temperature reading within safe operating bounds. | Yes |
| `FAIL` | Out-of-range temperature reading (1 each for stores 3, 7, 8). | No |

## Reporting Caveats

- Store s05 maintains 0 out-of-range readings for the operational window 2026-08-01 through 2026-08-06.
- Table `temperature_excursions` contains 0 rows; out-of-range events must be aggregated directly from the 384 rows in `temperature_readings`.
- Table `corrective_actions` contains 0 rows; corrective measures for the 3 out-of-range readings (stores 3, 7, 8) are not tracked in a separate table.
- All 96 rows in `sanitation_checks` represent completed checks between 2026-08-01 and 2026-08-06 with zero missed entries.