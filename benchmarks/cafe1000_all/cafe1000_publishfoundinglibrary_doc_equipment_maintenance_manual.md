# Equipment Maintenance Manual: Espresso, Filtration & Grinder Calibration

Operational inventory covers 120 `equipment` assets deployed across 20 stores, serviced by 4 `service_vendors` with asset records established 2026-07-15.

## Terminology

| Term | Definition |
| --- | --- |
| Dial-in Calibration | Daily espresso grinder adjustment event logged under type code `ZDIAL`. |
| Preventive Maintenance | Scheduled servicing protocol for espresso machines, water filtration, and grinders. |
| Burr Service Life | Maximum grind cycle or bean mass threshold before mandatory burr replacement. |
| Filter Lifecycle | Interval tracking cartridge replacement based on calendar days or gallon throughput. |

## Bespoke Formulas & Thresholds

- **Grinder Burr Replacement Trigger**: Replaced when cumulative espresso bean mass exceeds 500 kg or dial-in grind size index moves $\ge 3$ full steps off nominal zero baseline.
- **Water Filter Service Interval**: Evaluated via `water_filter_changes`; mandatory replacement occurs every 180 calendar days or upon exceeding scheduled gallon threshold.
- **Espresso Daily Dial-In Window**: Every grinder must have at least one valid calibration entry logged in `grinder_calibrations` prior to opening shift (earliest scheduled shift template `05:30`).
- **PM Compliance Rate**: Calculated as $\text{count}(\text{completed PM orders}) \div \text{count}(\text{scheduled PM orders})$ generated in `maintenance_work_orders`.

## Status Code Encodings

| Stored value | Meaning | Counts as Valid Compliance |
| --- | --- | --- |
| `ZDIAL` | Morning dial-in grind calibration log in `grinder_calibrations` | Yes |
| `PM_COMP` | Preventive maintenance executed per schedule | Yes |
| `PM_PEND` | Scheduled maintenance awaiting service vendor dispatch | No |
| `PM_OVER` | Maintenance order exceeded scheduled SLA window | No |

## Reporting Caveats

- Database state as of 2026-08-01 04:00:00 reflects 0 historical rows in `grinder_calibrations`, `maintenance_work_orders`, and `water_filter_changes` despite 120 registered `equipment` rows.
- Vendor contracts for external technicians are partitioned across exactly 4 active entities in `service_vendors`.
- Store equipment queries must join through `equipment` and the 20 active `stores` located in the `America/Los_Angeles` timezone.