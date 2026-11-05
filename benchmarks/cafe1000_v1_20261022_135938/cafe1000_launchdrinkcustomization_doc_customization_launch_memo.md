# Drink Customization Rollout — Operational Reference

## Terminology

| Term | Definition |
| --- | --- |
| `milk_choice` | Nullable VARCHAR column on `receipt_lines` storing the selected beverage milk modifier. |
| Cutover | Day 8 operational release enforcing mandatory single-select modifier selection at POS. |
| Applicable Beverage | Beverage menu category requiring a milk selection prior to line completion. |
| Zero-Backfill | Operational data policy leaving historical pre-launch `receipt_lines` unmodified as `NULL`. |

## Modifier Encodings

| Stored value | Meaning | Upcharge | Counts as Plant-Based |
| --- | --- | --- | --- |
| `regular` | Standard dairy base option. | +$0.00 | No |
| `oat` | Plant-based oat milk alternative. | +$0.70 | Yes |
| `soy` | Plant-based soy milk alternative. | +$0.70 | Yes |
| `NULL` | Historical line item prior to Day 8 rollout. | +$0.00 | No |

## Metrics

- **Plant-Based Share** = COUNT(CASE WHEN `milk_choice` IN ('oat', 'soy') THEN 1 END) ÷ COUNT(CASE WHEN `milk_choice` IS NOT NULL THEN 1 END) from `receipt_lines`.
- **Beverage Average Unit Price** = SUM(`line_total`) ÷ SUM(`quantity`) from `receipt_lines` filtered to applicable beverage classes.
- **Modifier Attach Compliance** = COUNT(CASE WHEN `milk_choice` IS NOT NULL THEN 1 END) ÷ COUNT(*) from `receipt_lines` for post-cutover applicable beverages; threshold is 1.00.

## Reporting Caveats

- All 11,646 historical rows in `receipt_lines` (`__snapshot_receipt_lines_v1`, covering 5,320 receipts from 2026-08-01 to 2026-08-07) retain `milk_choice = NULL`.
- Do not backfill or impute `'regular'` into pre-launch `NULL` rows; longitudinal queries must filter by transaction timestamp.
- Exclude `milk_choice IS NULL` rows from plant-based share denominators to prevent understating adoption rates.
- The POS modifier button layout enforces strict single-select validation across all 18 active registers; multiple milk choices per line item are rejected.