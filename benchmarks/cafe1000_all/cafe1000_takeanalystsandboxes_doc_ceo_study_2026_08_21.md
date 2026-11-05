# CEO Store Network Performance Ranking Reference

## Terminology

| Term | Definition |
| --- | --- |
| Store Network | 26 properties across 2 brands, 3 regions, and 6 districts (8 corporate POS, 6 BB locations, 12 franchisees). |
| Guest Throughput | Total customer transactions completed at store registers (`receipts` volume of 16,112 transactions). |
| Revenue Productivity | Gross POS register item sales (`receipt_lines` volume of 40,515 lines totaling $183,326.85). |
| CEO Ranking Scorecard | Network-wide evaluation model defined in `sbx_ceo_store_ranking` benchmarking sales, throughput, and margin. |

## Bespoke Metric Formulas

- **Average Ticket**: `receipts.total_amount` ÷ COUNT(`receipts.receipt_id`); corporate benchmark is $11.05 ($178,032.88 across 16,112 orders).
- **Franchise Daily Sales Productivity**: SUM(`franchise_daily_sales_reports.gross_sales`) ÷ COUNT(`report_id`); benchmark is $58.23 ($13,976.00 across 240 reports).
- **Modifier Revenue Contribution**: SUM(`receipt_line_modifiers.price_adjustment`); generates $20,313.45 across 27,984 attachments ($0.73 average).
- **Cash Discrepancy Rate**: SUM(`int_cash_variances.variance_amount`) ÷ COUNT(`session_id`); stands at -$0.08 per session (-$18.00 total across 234 reconciliations).

## Status Encodings

| Stored Value | Meaning | Counts Toward Ranking |
| --- | --- | --- |
| `ZREL` | Released loyalty member status tracked in `member_zrel_count_2026_08_21`. | Yes |
| `VOID` | Cancelled register ticket prior to tender (316 rows in `receipt_voids`). | No |
| `REFUND` | Reversal of completed sale (40 transactions in `refunds` totaling $264.00). | No |
| `COMP` | Manager beverage comp tracked in `rpt_shift_comp_ratio_daily` ($2,778.26 total). | No |

## Reporting Caveats

- `sbx_ceo_store_ranking` contains 0 rows as of 2026-08-21 14:00:00; rankings must be computed directly from `receipts`, `pos_s01_tickets` through `pos_s08_tickets`, and `bb_tbl_ticket`.
- Franchise data covers 12 franchisees (`fr_f01` to `fr_f12`) between 2026-08-01 and 2026-08-20 (20 daily records each, 240 total).
- Acquired brand tickets reside separately in `bb_tbl_ticket` (13,521 rows, $118,649.50 gross) and store exports (`bb_bb01` to `bb_bb06`) for 2026-08-15 to 2026-08-20.
- Online orders (4,590 rows in `online_orders`, $39,193.25) must not be attributed to walk-in register throughput.