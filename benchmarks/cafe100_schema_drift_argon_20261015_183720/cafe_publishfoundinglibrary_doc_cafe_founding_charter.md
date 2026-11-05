# Specialty Cafe — Founding Charter & Operational Reference

State as of 2026-08-01 04:00:00: 2 `registers`, 4 `menu_lines`, 16 `menu_items`, 14 `employees` across 6 `job_roles`, 100 `loyalty_members` across 3 `loyalty_tiers`, 60 `gift_cards`, and 0 `receipts`.

## 1. Terminology & Daily Schedule

| Term | Definition |
| --- | --- |
| Morning Deliveries | Dairy and pastry receiving at 05:30; logs to `goods_receipts` against `purchase_orders` (2 orders, 9 lines). |
| Dial-in Calibration | Grinder testing from 05:30 to 06:00; logs to `grinder_calibrations` (0 rows at 04:00:00). |
| Counter Service | Active POS hours from 06:00 to 14:00 daily across 2 `registers` (`register_sessions`). |
| Barista Shift Drinks | Staff beverage allowance at 10:00; recorded as comps or `waste_log`, never customer revenue. |
| Register Settlement | Drawer close at 14:00; populates `cash_drawer_counts`, `register_reconciliations`, and `card_settlements`. |
| Daily Ledger Posting | Accounting cutoff at 15:00; posts to `journal_entries` and `journal_lines` across 32 `gl_accounts`. |
| Document Publishing | Summary generation at 15:30; populates `daily_sales_summary`, `daily_menu_line_sales`, and `daily_kpi_scorecard`. |

## 2. Metrics & Thresholds

- **Base Menu Price Average** = AVG(`menu_items` price) = $4.34 across 16 items ($69.50 total catalog price; `menu_item_price_history` sums to $136.00, avg $8.50).
- **Modifier Price Average** = AVG(`modifier_options` price) = $0.62 across 8 options in 3 `modifier_groups` ($4.95 total).
- **Pre-Launch Gift Card Liability** = SUM(`gift_card_transactions` amount) = $2,150.00 across 60 transactions (avg $35.83).
- **Cost Center Budget** = SUM(`budget_lines` amount) = $36,100.00 across 4 `cost_centers` (avg $9,025.00 per line in 1 `budgets` record).
- **Open PO Commitment** = SUM(`purchase_orders` amount) = $1,111.80 across 2 orders (avg $555.90; 9 `purchase_order_lines` sum to $55.15, avg $6.13).

## 3. Core Menu Lines & Governance Encodings

| Stored Value / Entity | Meaning | Counts Toward POS Revenue |
| --- | --- | --- |
| `Espresso Classics` | Core `menu_lines` category (1 of 4). | Yes |
| `Latte & Specialty Drinks` | Core `menu_lines` category (2 of 4). | Yes |
| `Filter & Cold Brew` | Core `menu_lines` category (3 of 4). | Yes |
| `Artisanal Pastries & Toast` | Core `menu_lines` category (4 of 4). | Yes |
| `gift_card_transactions` | Initial load on 2026-08-01 (60 rows, $2,150.00). | No (deferred until redeemed in `receipt_payments`) |

## 4. Reporting Caveats

- At 2026-08-01 04:00:00 (pre-open), all transactional sales, calibration, receiving, labor punch, and ledger tables have 0 rows; only seed/pre-launch records (35 total executed transactions) exist.
- `shift_templates` (6 rows) start times span 05:30 to 06:00; `employees` (14) and `green_coffee_lots` (4) date from 2026-07-25, `permits_licenses` (4) from 2026-06-02, `equipment` (15) from 2026-05-03, and `pay_periods` (1) is dated 2026-08-14.
- Inventory tracks 40 `ingredients` (with 40 `par_levels` and 40 `supplier_price_lists` totaling $820.00, avg $20.50) and 16 `recipes` (25 `recipe_components`) across 4 `storage_locations` and 6 `suppliers`.
- Off-premise channels (`delivery_partners`: 2, `catering_accounts`: 3) have 0 orders at 04:00:00.