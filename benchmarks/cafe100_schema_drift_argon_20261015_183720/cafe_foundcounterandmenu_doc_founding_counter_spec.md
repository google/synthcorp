# Roast & Ritual Cafe — Counter, POS & Menu Founding Specification

State at `2026-08-01 01:00:00` (USD): 2 `registers` (`REG1`, `REG2`), 16 `menu_items`, 100 `loyalty_members`, 60 `gift_cards`, 2 `delivery_partners`, 3 `catering_accounts`, 1 `promotions` row, 1 `loyalty_rewards` row, and 10 executed founding transactions.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Founding Member | Initial `loyalty_members` cohort (100 rows on `2026-08-01`) assigned to `Bronze` tier with 100 bonus points in `loyalty_point_ledger` (100 rows). |
| Deterministic Gift Card | Any `gift_cards` row (60 rows on `2026-08-01`) prefixed with `'6038'`. |
| Beverage Item | `menu_items` where `is_beverage = 1` (12 items across `Drip Coffee`, `Espresso Classics`, `Latte & Specialty Drinks`). |
| Pastry Item | `menu_items` where `is_beverage = 0` (4 items in `Fresh Bakery`). |
| Modifier Group | The 3 `modifier_groups` (`size`, `extra_shot`, `syrup`) mapping to 8 `modifier_options`. |

## 2. Metrics & Baseline Totals

- **Settled Guest Revenue** = SUM(`receipts` amount) WHERE status = `'ZREL'`. Currently $0.00 across 0 `receipts`.
- **Menu Catalog Baseline** = 16 `menu_items` totaling $69.50 (average $4.34); 16 `menu_item_price_history` rows totaling $136.00 (average $8.50).
- **Modifier Upcharge Baseline** = 8 `modifier_options` totaling $4.95 (average $0.62).
- **Gift Card Issuance Liability** = SUM(`gift_card_transactions` amount); 60 records totaling $2,150.00 (average $35.83).

## 3. Status & Category Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Settled guest receipt (`receipts`). | Yes |
| `ZVOID` | Pre-payment voided receipt (`receipts`). | No |
| `ZDIAL` | Morning espresso dial-in calibration pull (`receipts`). | No |
| `ZCOMP` | Employee shift drink (`receipts`). | No |
| `is_beverage = 1` | Beverage item (12 rows in `menu_items`). | Yes (when `ZREL`) |
| `is_beverage = 0` | Fresh Bakery pastry item (4 rows in `menu_items`). | Yes (when `ZREL`) |

Loyalty tiers (`loyalty_tiers`, 3 rows): `Bronze`, `Silver`, `Gold`.

## 4. Reporting Caveats

- At `2026-08-01 01:00:00`, operational tables (`register_sessions`, `receipts`, `receipt_lines`, `receipt_payments`, `receipt_voids`, `refunds`, `online_orders`, `catering_orders`) have 0 rows.
- The $2,150.00 in `gift_card_transactions` (60 rows) is deferred liability on `'6038'` cards, not recognized POS sales.
- All 100 `loyalty_point_ledger` rows are opening `Bronze` bonus grants (100 points each), not purchase-earned points.
- Exclude `ZDIAL` and `ZCOMP` from guest sales; track both strictly as internal beverage shrinkage.