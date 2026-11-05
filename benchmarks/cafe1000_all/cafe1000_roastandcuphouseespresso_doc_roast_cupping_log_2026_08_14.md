# Roastery Quality & Production Log Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Green Coffee Lot | Raw bean delivery recorded in `green_coffee_lots`; 4 active lots received between 2026-07-25 and 2026-07-28. |
| Roast Batch | Single roasting charge logged in `roast_batches`; 5 production batches executed between 2026-08-02 and 2026-08-14. |
| Batch Input | Lot consumption link in `roast_batch_inputs` mapping raw beans charged into roasters (5 total inputs). |
| Cupping Session | Sensory quality score sheet in `cupping_sessions`; 5 sessions completed between 2026-08-02 and 2026-08-14. |
| Packaging Run | Conversion of roasted coffee into finished stock in `packaging_runs` (28 runs logged). |

## 2. Metric Formulas and Thresholds

- **Roast Profile Weight Loss** = (`green_weight` - `roasted_weight`) / `green_weight`, evaluating `roast_profiles` parameters ranging from 0.14 to 0.22 loss factor.
- **Cupping Score Evaluation** = Total score recorded in `cupping_sessions`; must meet specialty threshold (>= 80.0) prior to scheduling release.
- **Lot Depletion** = Initial lot weight in `green_coffee_lots` minus cumulative consumption in `roast_batch_inputs`; reconciled against inventory movements.
- **Grinder Calibration Drift** = Dial-in setting recorded in `grinder_calibrations`; allowable operational range spans 16.0 to 38.0 across 226 calibration events.

## 3. Production & Inventory Status Encodings

| Stored value | Meaning | Usable for Fulfillment |
| --- | --- | --- |
| `RELEASED` | Sensory evaluation complete and approved for blending/packaging across 28 `packaging_lots`. | Yes |
| `HELD` | Quality quarantined under inspection (`quality_holds` currently contains 0 records). | No |
| `DEPLETED` | Raw lot balance fully exhausted across the 4 `green_coffee_lots`. | No |

## 4. Reporting Caveats

- `quality_holds` contains 0 records as of 2026-08-14 08:00:00; batches bypass quarantine when cupping evaluation passes immediately.
- `finished_goods_inventory` tracks 28 SKU positions across 133 finished goods movements between 2026-08-01 and 2026-08-14.
- All 5 production roast batches map 1:1 to single `roast_batch_inputs` records and correspond exactly to 5 logged `cupping_sessions`.