# Roast & Ritual Board Deck Sales Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Frozen sales data | Transactions partitioned through Day 25 (2026-08-25 23:59:59) for board review. |
| Brand scope | Roast & Ritual company and franchise stores only; excludes Bean Barn network. |
| Voided ticket | Receipt canceled before or at tender, logged in `receipt_voids` (414 rows). |
| Refunded ticket | Reversal processed after settlement, logged in `refunds` (48 rows, $352.00 total). |

## 2. Bespoke Metric Formulas and Thresholds

- **Frozen Net Sales**: SUM(`receipts.total_amount`) - SUM(`refunds.refund_amount`) where `receipts.receipt_date <= '2026-08-25'` and `receipts.receipt_id NOT IN (SELECT receipt_id FROM receipt_voids)`.
- **Average Ticket Size**: SUM(`receipts.total_amount`) / COUNT(`receipts.receipt_id`); overall baseline is $11.75 across 22,399 receipts ($263,248.00 gross).
- **Modifier Contribution**: SUM(`receipt_line_modifiers.amount`) / SUM(`receipt_lines.line_amount`), tracking $23,690.25 across 32,808 modifiers against $266,573.15 base line sales.
- **Franchise Daily Average**: SUM(`franchise_daily_sales_reports.gross_amount`) / COUNT(`franchise_daily_sales_reports.id`), establishing $57.81 average across 324 reports ($18,732.00 gross).

## 3. Status and Entity Encodings

| Stored value | Meaning | Included in Board Deck |
| --- | --- | --- |
| `Roast & Ritual` | Core brand identity across 20 stores (`brands` = 2, `stores` = 26) | Yes |
| `Bean Barn` | Acquired convenience brand (6 stores, `stg_bb_stores` = 6) | No |
| `receipt_voids` | Voided transaction records (414 records in `receipt_voids`) | No |
| `refunds` | Processed customer refunds (48 records, $352.00 value) | Deducted from Gross |

## 4. Reporting Caveats

- Sales freeze halts at 2026-08-25; Day 26 through Day 28 activity (up to 2026-08-28 19:00:00 simulation timestamp) is excluded from board figures.
- Bean Barn transactions (`bb_tbl_ticket` = 14,800 rows; `stg_bb_tickets` = 2,023 rows) are quarantined and must not be blended into Roast & Ritual metrics.
- Exclude all 414 entries in `receipt_voids` to prevent inflating store network traffic and gross volume.
- Presentation aggregates derive strictly from `sbx_marco_board_deck_sales_final2`, deprecating intermediate tables `sbx_marco_board_deck_sales` and `sbx_marco_board_deck_sales_final`.