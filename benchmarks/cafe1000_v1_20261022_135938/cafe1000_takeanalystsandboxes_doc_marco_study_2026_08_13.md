# Marco Board Deck Sales Reconciliation — Days 1-24 Reference

Operational validation reference for core chain sales reconciliation, isolating non-Bean Barn performance using `sbx_marco_board_deck_sales_final2`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Core Chain | Marco brand company-operated stores (`pos_s01`–`pos_s08`) and franchise units (`fr_f01`–`fr_f12`). |
| Bean Barn | Excluded secondary brand; isolated across `stg_bb_*` staging tables (`stg_bb_tickets` = 0 rows). |
| Board Pack Sales | High-level monthly reporting aggregated in `rpt_board_pack_monthly` (6 rows, $168,946.10). |
| Flash Sales | Store-level daily operational totals tracked in `daily_sales_summary` (96 rows). |

## 2. Bespoke Metric Formulas & Thresholds

- **Chain Net Sales** = SUM(`receipts.total_amount`) − SUM(`pos_discounts_raw.discount_amount`); baseline `receipts` is $101,861.01 across 9,885 records, less $2,832.95 discounts (4,898 records).
- **Franchise Daily Contribution** = SUM(`franchise_daily_sales_reports.gross_amount`); totals $8,340.00 across 144 reports (average ticket $57.92).
- **Line-Item Gross Sales** = SUM(`receipt_lines.amount`); exactly $104,949.25 across 23,531 lines (average $4.46 per line item).
- **Modifier Revenue Contribution** = SUM(`receipt_line_modifiers.amount`); represents $13,038.25 across 17,558 modifier records (average $0.74).

## 3. Brand and Entity Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `pos_s01`–`pos_s08` | Marco company stores (e.g. S01: 1,562 tickets, $16,049.92). | Yes |
| `fr_f01`–`fr_f12` | Franchise locations (12 reports each; e.g. F01: $700.00). | Yes |
| `stg_bb_*` | Bean Barn integration entities (0 rows across all BB tables). | No |
| `receipt_voids` | Voided POS tickets (195 rows excluded from net sales). | No |

## 4. Reporting Caveats

- `sbx_marco_board_deck_sales_final2` contains 0 rows; queries must read directly from source marts (`rpt_board_pack_monthly`, `receipts`, `franchise_daily_sales_reports`).
- Brand exclusion is mandatory: filter `dim_brand` to exclude Bean Barn (`brands` table contains 2 rows).
- Current database window for POS transactions spans 2026-08-01 through 2026-08-13 (9,885 tickets); Days 14–24 require downstream model replication.
- In-store POS tenders total $91,981.04 across 8,185 records, reconciling against 201 `pos_z_reports` ($91,981.04).