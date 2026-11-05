# Grinder Burr Replacement & Calibration Maintenance Report (2026-08-09 08:00:00)

Database state at `2026-08-09 08:00:00`: 15 `equipment` rows, 4 `service_vendors` rows, 3 `maintenance_work_orders` rows, and 20 `grinder_calibrations` rows (`shot_time_s` range `26.0` to `30.0`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Extraction Drift | Progressive change in `shot_time_s` and `yield_g` caused by burr dulling, triggering preventive maintenance. |
| Upward Grind Shift | Coarser (higher numerical) `grind_setting` required in `grinder_calibrations` after installing fresh burrs and zeroing the dial collar to prevent over-extraction. |
| Preventive Burr Replacement | Scheduled service by `Pacific Espresso Service` installing new OEM flat steel burrs, aligning the burr carrier, and zeroing the dial collar. |

## 2. Completed Work Orders & Post-Service Calibrations

| `work_order_id` | `equipment_id` (`equipment_name`) | `vendor_name` | Window (`opened_ts` – `closed_ts`) | `cost` | `calibration_id` | `grind_setting` | `dose_g` / `yield_g` / `shot_time_s` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `2` | `2` (`Espresso Grinder 1`) | `Pacific Espresso Service` | `2026-08-09 08:00:00` – `09:00:00` | `$240.00` | `20` | `3.5` | `18.5`g / `37.0`g / `27.5`s |
| `3` | `3` (`Espresso Grinder 2`) | `Pacific Espresso Service` | `2026-08-09 08:00:00` – `09:00:00` | `$260.00` | `19` | `3.7` | `18.5`g / `37.0`g / `28.5`s |

- **Issue (`work_order_id` 2 & 3)**: `Scheduled preventive burr replacement due to dulling and extraction drift`.
- **Resolution (`work_order_id` 2 & 3)**: `Installed new OEM flat steel burrs, aligned burr carrier, and zeroed dial collar`.

## 3. Metrics & Thresholds

- **Total Burr Replacement Spend** = `SUM(cost)` FROM `maintenance_work_orders` WHERE `work_order_id IN (2, 3)` AND `wo_status = 'CLOSED'` = `$500.00`.
- **Brew Ratio** = `yield_g / dose_g` FROM `grinder_calibrations`. Target `2.0` (`37.0 / 18.5` on `calibration_id` `19` and `20`).
- **Shot Time Window** = `shot_time_s` in `grinder_calibrations` must stay within `26.0`s–`30.0`s; post-replacement shots ran at `27.5`s (`Espresso Grinder 1`) and `28.5`s (`Espresso Grinder 2`).

## 4. Status Encodings

| Stored value | Meaning | Counts toward maintenance spend |
| --- | --- | --- |
| `CLOSED` | Work order completed, equipment calibrated and returned to service. | Yes |

## 5. Reporting Caveats

- Fresh burrs create an immediate upward shift in `grinder_calibrations.grind_setting` (`3.5` on `equipment_id = 2`, `3.7` on `equipment_id = 3`); do not flag this step-change as anomalous drift.
- `calibration_id` ordering (`19` for `equipment_id = 3`, `20` for `equipment_id = 2`) is inverse to `work_order_id` (`2` and `3`); join on `equipment_id` and timestamp rather than sequential ID order.