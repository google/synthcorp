# Equipment Maintenance Reference: Grinder Burr Replacement

## Terminology

| Term | Definition |
| --- | --- |
| Zero-Point Calibration | Mechanical procedure to zero burr clearance and establish the baseline reference before setting operational grind levels. |
| Dial-In Extraction | Espresso parameter validation targeting an 18.0g `dose_g` to 36.0g `yield_g` recipe within 25.0–30.0s `shot_time_s`. |
| Work Order Status | Lifecycle marker in `maintenance_work_orders` indicating maintenance execution state. |

## Calibration Metrics & Formulas

- **Brew Ratio** = `yield_g` ÷ `dose_g`. Target threshold is 2.00 (18.0g dose yielding 36.0g liquid).
- **Target Extraction Window** = `shot_time_s` between 25.0s and 30.0s inclusive for standard 18.0g:36.0g extractions.
- **Post-Replacement Setting Shift** = Calibrated baseline shifted to `grind_setting` = 2.8 on `equipment_id` 47 (yielding 36.0g in 29.0s) and `grind_setting` = 2.7 on `equipment_id` 92 (yielding 36.0g in 28.0s).
- **Maintenance Cost Total** = SUM(`cost`) where `wo_status = 'Closed'`; fixed at $350.00 per burr replacement event.

## Status Encodings

| Stored value | Meaning | Counts toward maintenance completion |
| --- | --- | --- |
| `Closed` | Maintenance completed, chamber cleaned, burrs zeroed, and dial-in verified. | Yes |

## Reporting Caveats

- Burr replacement events specifically cite `work_order_id` 2 (`store_id` 4, `equipment_id` 47) and `work_order_id` 3 (`store_id` 7, `equipment_id` 92); both record `cost` = 350.0 and `wo_status` = 'Closed'.
- Test logs include pre-calibration trial doses (e.g., 16.0g, 17.5g, 19.5g); filter to `dose_g` = 18.0 and `yield_g` = 36.0 when assessing operational dial-in compliance.
- Do not average `grind_setting` across disparate equipment; zero-point calibration shifts physical settings independently per grinder unit.