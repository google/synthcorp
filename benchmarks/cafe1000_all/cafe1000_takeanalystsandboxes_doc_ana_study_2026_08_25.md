# Ana Menu Price Elasticity and Promotional Lift Evaluation (sbx_ana)

## 1. Terminology

| Term | Definition |
| --- | --- |
| Test Store | Assigned store receiving promotional pricing interventions in `sbx_ana_promo_lift_test`. |
| Control Store | Matched non-intervention store tracked in `sbx_ana_promo_lift_control` for baseline comparison. |
| Promotional Lift | Incremental revenue and unit gains recorded across 128 rows in `mkt_mart_promo_lift`. |
| Menu Reprice Pilot | Staged item re-evaluations tracked under `tmp_menu_reprice_20260810` across 6 items. |

## 2. Bespoke Metric Formulas & Thresholds

- **Promotional Lift ($)** = `mkt_mart_promo_lift.incremental_sales` reading test versus control deltas; mart benchmark totals $24,249.34 across 128 records (mean $189.45/record).
- **Price Elasticity of Demand (PED)** = (`receipt_lines.quantity` delta ÷ base quantity) ÷ (`menu_item_price_history.price` delta ÷ base price); targets inelastic response (|PED| < 1.0) on core 16 `menu_items`.
- **Net Margin Impact ($)** = SUM(`receipt_lines.line_total` − `receipt_lines.item_cost`); must remain positive relative to pre-promotion run rates across 71,545 total receipt lines.
- **Redemption Rate** = COUNT(`promotion_redemptions.redemption_id`) ÷ COUNT(`receipts.receipt_id`); evaluates adoption across 5,513 redemptions over 3 active `promotions`.

## 3. Status and Cohort Encodings

| Stored value | Meaning | Counts in Study |
| --- | --- | --- |
| `TEST` | Pilot store receiving updated price list or promotion | Yes |
| `CONTROL` | Baseline store maintaining standard price lists | Yes |
| `APPLIED` | Approved price change request (1 row in `price_change_requests`) | Yes |
| `VOIDED` | Cancelled receipt line; 372 rows in `receipt_voids` | No |

## 4. Reporting Caveats

- Tables `sbx_ana_menu_elasticity`, `sbx_ana_menu_elasticity_prices`, `sbx_ana_promo_lift_test`, and `sbx_ana_promo_lift_control` currently hold 0 rows; production queries must source `mkt_mart_promo_lift` directly.
- The active promotional lift window runs strictly from 2026-08-12 to 2026-08-24.
- Repricing pilot scope is restricted to the 6 menu items modified in `tmp_menu_reprice_20260810` (totaling $21.25, average $3.54).
- Gross calculations must deduct 48 `refunds` ($352.00) and 372 `receipt_voids` from the $341,173.40 base line sales.