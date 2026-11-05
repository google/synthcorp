# Store s06 Food Safety Log Reference

Operational window 2026-08-01 to 2026-08-06: 384 system `temperature_readings` and 96 completed `sanitation_checks` recorded across the estate.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Cold Holding | Continuous refrigeration monitoring for perishable ingredients. Target standard is $\le 41^\circ\text{F}$. |
| Hot Holding | Continuous thermal monitoring for heated food items. Target standard is $\ge 135^\circ\text{F}$. |
| Sanitation Check | Documented operational hygiene log in `sanitation_checks` completed per shift. |
| Out of Range | Equipment temperature reading failing statutory holding thresholds. |

## 2. Safety Metrics & Thresholds

- **Out-of-Range Frequency** = COUNT(`reading_id`) where holding thresholds are breached. Stores with excursions: Store 3 (1), Store 7 (1), Store 8 (1); Store s06 maintained 0 out-of-range events.
- **Completed Sanitation Rate** = COUNT(`check_id`) WHERE `status = 'COMPLETED'` divided by scheduled checks. Network total is 96 completed checks.
- **Refrigeration Excursion Threshold** = Breached when recorded `temperature` in `temperature_readings` exceeds $41^\circ\text{F}$.
- **Hot Holding Threshold** = Breached when recorded `temperature` in `temperature_readings` falls below $135^\circ\text{F}$.

## 3. Status Encodings

| Stored value | Meaning | Food safety compliant |
| --- | --- | --- |
| `COMPLETED` | Scheduled sanitation routine inspected and logged. 96 records total. | Yes |
| `IN_RANGE` | Equipment temperature within food safety limits. 381 readings across chain. | Yes |
| `OUT_OF_RANGE` | Temperature breach flagged: Store 3 (1), Store 7 (1), Store 8 (1). | No |

## 4. Reporting Caveats

- Store s06 logged zero out-of-range temperature excursions; the 3 chain-wide exceptions are isolated to `store_id` 3, 7, and 8.
- Dedicated `temperature_excursions` table contains 0 rows; all excursion analysis must query `temperature_readings` directly.
- All 96 `sanitation_checks` records reflect completed audits between 2026-08-01 and 2026-08-06; no partial checks are stored.
- Monitoring covers 120 baseline units in `equipment` originally onboarded 2026-07-15.