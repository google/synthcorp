# HACCP Food Safety Plan Reference Guide

Operating standard for 20 stores, 32 storage locations, and 120 registered equipment assets as of 2026-08-01 04:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| CCP-1 (Cold Storage) | Walk-in and reach-in refrigeration holding dairy at or below 40.0°F. |
| CCP-2 (Milk Steaming) | Steam wand sanitization and purge cycle executed immediately post-frothing. |
| Excursion | Continuous storage temperature exceeding 41.0°F for > 120 cumulative minutes. |
| Sanitization Cycle | 60-day chemical descaling and biological rinse for ice storage bin equipment. |

## 2. Bespoke Metrics & Thresholds

- **Cold Storage Compliance Rate** = COUNT(`reading_id` WHERE `temp_f` <= 40.0) ÷ COUNT(`reading_id`) from `temperature_readings`. Standard threshold is 100%.
- **Excursion Duration** = MAX(`recorded_at`) − MIN(`recorded_at`) from `temperature_readings` grouped by `storage_location_id` where `temp_f` > 41.0. If duration exceeds 2.0 hours, corrective disposition triggers discard.
- **Steam Wand Sanitization Rate** = COUNT(`sanitation_checks` WHERE `task_status = 'PASS'`) ÷ COUNT(`shift_templates`) across 20 stores. Target is 1.0 per operational shift.
- **Ice Machine PM Adherence** = COUNT(`maintenance_work_orders` WHERE `task_type = 'ICE_DESCALING'`) ÷ 120 `equipment` units per 60-day interval.

## 3. Status Encodings

| Stored value | Meaning | Food safety compliance |
| --- | --- | --- |
| `PASS` | Temperature <= 40.0°F or sanitization verified within limits. | Yes |
| `MONITOR` | Reach-in temperature between 40.1°F and 41.0°F during defrost cycle. | Yes |
| `EXCURSION` | Temperature > 41.0°F requiring quarantine or product destruction. | No |
| `DISCARD` | Corrective action: product disposed in `waste_log` due to critical threshold breach. | No |

## 4. Reporting Caveats

- As of 2026-08-01 04:00:00, operational tables `temperature_readings`, `temperature_excursions`, and `corrective_actions` contain 0 rows; production queries return empty sets until morning shift openings.
- Equipment inventory tracks 120 active units commissioned 2026-07-15; ice machines and espresso steamers not mapped to a store asset tag default to the 32 `storage_locations`.
- Active food safety compliance depends on 16 health `permits_licenses` established 2026-01-01 and 8 `supplier_certifications` valid through 2027-08-01.