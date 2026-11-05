# Store Food Safety Log Summary & Monitoring Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Temperature-controlled refrigeration maintained at or below 41°F. |
| Hot Holding | Temperature-controlled equipment maintained at or above 135°F. |
| Excursion | A temperature reading outside verified cold or hot holding limits. |
| Sanitation Check | Hygiene inspection logged in the `sanitation_checks` table. |

## 2. Metric Formulas and Thresholds

- **Out-of-Range Count** = COUNT(`reading_id`) in `temperature_readings` where `temperature` > 41°F (refrigeration) or `temperature` < 135°F (hot holding).
- **Sanitation Completion Total** = COUNT(`check_id`) logged in `sanitation_checks`; exactly 64 checks logged chain-wide between 2026-08-01 and 2026-08-04.
- **Cold Holding Safety Limit** = Temperature reading $\le$ 41.0°F logged from refrigeration units.
- **Hot Holding Safety Limit** = Temperature reading $\ge$ 135.0°F logged from hot holding units.

## 3. Store Excursion Audit

| Store ID | Out-of-Range Count | Monitoring Status |
| --- | --- | --- |
| `3` | 1 | Out of range |
| `4` | 1 | Out of range |
| `7` | 1 | Out of range |
| `2` (s02) | 0 | Compliant |

## 4. Reporting Caveats

- Total food safety records logged between 2026-08-01 and 2026-08-04 comprise 256 `temperature_readings` and 64 `sanitation_checks`.
- Only stores 3, 4, and 7 registered temperature excursions (1 count each); store s02 logged zero out-of-range readings.
- Daily food safety log summaries reflect excursion activity: 2026-08-01 (2 rows), 2026-08-02 (1 row), 2026-08-03 (1 row), and 2026-08-04 (3 rows).
- Temperature logs and sanitation checks are evaluated per calendar date; records do not roll over to subsequent operational shifts.