# Ana Menu Price Elasticity and Promotional Lift Reference

Operational benchmark evaluation for menu repricing and promotion test models across 26 stores as of 2026-08-21 14:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Test Store | Pilot location applying updated pricing structures; defined in `sbx_ana_promo_lift_test`. |
| Control Store | Baseline location maintaining standard pricing from `price_list_items`; tracked in `sbx_ana_promo_lift_control`. |
| Promotional Lift | Incremental volume and revenue above base model; sourced from `mkt_mart_promo_lift`. |
| Price Elasticity | Ratio of percentage change in item quantity to percentage change in price. |

## 2. Bespoke Formulas & Thresholds

- **Menu Price Elasticity ($\epsilon$)** = `((SUM(rl.quantity) - SUM(base.quantity)) / SUM(base.quantity)) / ((miph.new_price - miph.old_price) / miph.old_price)` reading `receipt_lines.quantity` and `menu_item_price_history.unit_price`. Threshold: $\epsilon < -1.15$ triggers an inelastic margin loss flag.
- **Promotional Lift Rate** = `(SUM(mkt.lift_revenue) - SUM(mkt.baseline_revenue)) / SUM(mkt.baseline_revenue)` reading `mkt_mart_promo_lift.gross_revenue` (72 rows, $17,383.68 total). Lift target is $\ge 0.12$.
- **Promotion Redemption Ratio** = `COUNT(pr.redemption_id) / COUNT(DISTINCT r.receipt_id)` reading `promotion_redemptions` (4,652 rows) and `receipts` (16,112 rows, $178,032.88). Target is $\ge 0.25$.
- **Modifier Margin Drag** = `SUM(rlm.price) / SUM(rl.line_amount)` reading `receipt_line_modifiers` (27,984 rows, $20,313.45) against `receipt_lines` (40,515 rows, $183,326.85). Threshold cap is $0.15$.

## 3. Status Encodings

| Stored value | Meaning | Counts toward lift |
| --- | --- | --- |
| `ACTIVE` | Valid completed transaction line in `receipt_lines`. | Yes |
| `PROMO_APPLIED` | Receipt line associated with one of 3 `promotions`. | Yes |
| `VOID` | Cancelled order recorded in `receipt_voids` (316 records). | No |
| `REFUNDED` | Post-sale reversal in `refunds` (40 records, $264.00 total). | No |

## 4. Reporting Caveats

- Sandbox tables `sbx_ana_menu_elasticity`, `sbx_ana_promo_lift_test`, and `sbx_ana_promo_lift_control` currently hold 0 rows; hydrate baseline models directly from `mkt_mart_promo_lift` and `receipt_lines`.
- Re-pricing evaluation is constrained to 6 modified items in `tmp_menu_reprice_20260810` ($21.25 gross, $3.54 average ticket) and 22 records in `menu_item_price_history`.
- The promotional analysis window spans 2026-08-12 through 2026-08-20 for `mkt_mart_promo_lift`, whereas POS store tickets run from 2026-08-01 through 2026-08-21.
- Only 1 record exists in `price_change_requests`; do not filter test periods using approval status joins.