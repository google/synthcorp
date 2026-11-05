# Day 3 (2026-08-03) House Espresso Roast & Cupping Reference

Session timestamp: 2026-08-03 11:00:00. Green coffee sourced from `Highland Green Coffee Importers` (`supplier_id = 1`, contact `Tessa Lin`, `payment_terms_days = 14`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| `green_kg_in` | Unroasted coffee batch charge weight in kilograms prior to roasting. |
| `roast_weight_loss_ratio` | Proportion of batch mass lost to moisture evaporation and chaff shedding. |
| `roasted_kg_out` | Finished roasted coffee yield in kilograms available for espresso service. |
| `cupping_score` | Post-roast sensory quality evaluation score recorded for the batch. |

## 2. Batch Metrics & Formulas

- **Green Charge (`green_kg_in`)** = `11.69725880594801` kg (displays as `11.7` kg when rounded to one decimal place).
- **Roast Weight Loss Ratio (`roast_weight_loss_ratio`)** = `0.15` (15% moisture and chaff weight loss, giving an `85.0`% `roast_yield_pct`).
- **Roasted Yield (`roasted_kg_out`)** = `green_kg_in * (1 - roast_weight_loss_ratio)` = `11.69725880594801 * (1 - 0.15)` = `9.942669985055808` kg (rounded to `9.94` kg in summary logs).
- **Cupping Score (`cupping_score`)** = `85.3084959256969` (displays as `85.3` when rounded to one decimal place).

## 3. Supplier Category Encodings

The `suppliers` table contains 3 rows, all operating on `payment_terms_days = 14`:

| Stored `category` | `supplier_id` | `supplier_name` | `contact_name` | Counts as Roast Source |
| --- | --- | --- | --- | --- |
| `green coffee` | 1 | Highland Green Coffee Importers | Tessa Lin | Yes |
| `dairy` | 2 | Meadowbrook Dairy | Marcus Vance | No |
| `bakery` | 3 | Hearth & Crumb Artisan Bakery | Elena Rostova | No |

## 4. Reporting Caveats

- **No database roast table**: This document is the sole official record of the Day 3 (2026-08-03) roast batch; no roast or cupping table exists in the database schema.
- **Unfiltered join propagation**: Joining batch metrics to `suppliers` without filtering on `category = 'green coffee'` (or `supplier_id = 1`) erroneously duplicates `green_kg_in` (`11.7`), `roasted_kg_out` (`9.94`), and `cupping_score` (`85.3`) across `dairy` and `bakery` rows.
- **Precision vs. display rounding**: Summary views round `green_kg_in` to `11.7`, `roasted_kg_out` to `9.94`, and `cupping_score` to `85.3`; downstream queries requiring exact precision must apply the unrounded constants (`11.69725880594801` and `85.3084959256969`) and the `green_kg_in * (1 - 0.15)` formula.