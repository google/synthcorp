# Roastery Quality & Production Log Reference

Operational state through 2026-08-17 08:00:00 covering 4 green coffee lots, 6 roast batches, 6 cupping sessions, and 34 packaging runs.

## Terminology

| Term | Definition |
| --- | --- |
| Green Coffee Lot | Tracked intake unit in `green_coffee_lots` (4 active lots received 2026-07-25 to 2026-07-28). |
| Roast Batch | Single production run recorded in `roast_batches` consuming lot inputs via `roast_batch_inputs`. |
| Cupping Session | Sensory evaluation in `cupping_sessions` assessing sensory scores for completed roast batches. |
| Packaging Run | Output conversion from roast batches into warehouse packaging lots in `packaging_runs`. |

## Production & Quality Metrics

- **Roast Profile Development Ratio** = roast profile index reading between 0.14 and 0.22 from `roast_profiles`.
- **Sensory Cupping Score** = evaluated cupping total in `cupping_sessions`; batches require score ≥ 80.0 to clear quality hold.
- **Grinder Calibration Range** = setting value in `grinder_calibrations`; validated operating bounds are 15.0 to 38.0 across 274 calibration logs.
- **Finished Movement Rate** = outbound depletion quantity tracked across 155 movements in `finished_goods_movements`.

## Quality & Lot Encodings

| Stored value | Meaning | Counts as usable stock |
| --- | --- | --- |
| `green_coffee_lots` | Received unroasted inventory (4 lots total). | Yes |
| `roast_batches` | Completed roaster drum cycles (6 batches logged). | Yes |
| `cupping_sessions` | Sensory evaluation logged (6 sessions, 2026-08-02 to 2026-08-17). | Yes |
| `quality_holds` | Active quarantine flags (0 rows logged). | No |

## Reporting Caveats

- `quality_holds` contains 0 rows; all 6 batches between 2026-08-02 and 2026-08-17 cleared sensory audit without quarantine.
- Packaging inventory shows exactly 34 records each across `packaging_runs`, `packaging_lots`, and `finished_goods_inventory`.
- Green coffee lots date strictly between 2026-07-25 and 2026-07-28; batches roasted after 2026-08-17 08:00:00 do not exist.
- Finished movements count exactly 155 transactions, matching wholesale shipments (155 orders, $46,500.00 gross revenue).