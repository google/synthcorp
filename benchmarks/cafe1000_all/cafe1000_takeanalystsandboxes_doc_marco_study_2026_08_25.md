# Marco Board Deck Sales Reconciliation (Days 1–24)

Performance validation covering 2026-08-01 through 2026-08-24 across Marco chain operations, explicitly excluding Bean Barn.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Marco Chain Scope | 20 total operational units: 8 company-operated stores (`pos_s01`–`pos_s08`) and 12 franchise stores (`fr_f01`–`fr_f12`). |
| Bean Barn Exclusion | Explicit exclusion of brand 2 entities (6 locations in `bb_tbl_store` / `stg_bb_stores`) and associated tickets (`bb_tbl_ticket`). |
| Franchise Sales Feed | 288 daily sales summaries (`franchise_daily_sales_reports`) covering 12 franchisees over 24 reporting days. |

## 2. Bespoke Metrics & Thresholds

- **Corporate Store Gross Revenue** = SUM(`pos_tenders.amount`) across stores `s01` through `s08`; totals $209,595.58 across 16,699 tenders (verified against 408 `pos_z_reports` at $209,595.58).
- **Franchise Gross Sales** = SUM(`franchise_daily_sales_reports.gross_amount`); totals $16,708.00 across 288 daily report rows (average $58.01 per store-day).
- **Consolidated Marco Chain Sales** = Corporate POS gross revenue ($209,595.58) + Franchise gross sales ($16,708.00); yields $226,303.58.
- **Corporate Ticket Average** = SUM(`pos_ticket_items_raw.price`) ÷ COUNT(`pos_tickets_raw.ticket_id`); baseline is $4.54 across 44,754 raw item records totaling $202,976.15.

## 3. Brand & Store Category Encodings

| Stored Value / Prefix | Entity Meaning | Included in Marco Board Deck |
| --- | --- | --- |
| `pos_s01` .. `pos_s08` | Marco Company-Operated Stores (8 units) | Yes |
| `fr_f01` .. `fr_f12` | Marco Franchise Partner Units (12 agreements) | Yes |
| `bb_bb01` .. `bb_bb06` | Bean Barn Retail Units (6 stores in `dim_store`) | No |
| `Brand 1` | Core Marco Coffee Brand (`dim_brand`) | Yes |
| `Brand 2` | Bean Barn Acquired Brand (`dim_brand`) | No |

## 4. Reporting Caveats

- All Bean Barn sources (`bb_tbl_ticket` with 14,156 rows / $126,218.00 and `stg_bb_tickets` with 1,556 rows / $17,204.12) must be excluded from `sbx_marco_board_deck_sales_final2`.
- Franchise data arrives strictly as daily summaries (288 rows); it does not join directly to `pos_ticket_items_raw`.
- Cut off queries at `2026-08-24 23:59:59`; August 25 records are incomplete due to the 2026-08-25 14:00:00 simulation snapshot timestamp.
- Wholesale order revenue ($67,200.00 across 224 `wholesale_orders`) posts under separate commercial GL accounts and is excluded from retail board deck sales.