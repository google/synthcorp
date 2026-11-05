# Store s08 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Finalized net revenue extracted from POS register Z-reports after promotions and item discounts. |
| Sales Flash | Daily preliminary revenue extract compiled across operational stores (`store_id` 1 through 8). |
| Void Count | Total post-order transaction cancellations recorded in register audit logs. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `pos_z_reports` / daily flash summary; Store 8 reflects $718.30, network stores 1–8 sum to $6,669.87.
- **Total Void Count** = COUNT(`void_id`) from `receipt_voids`; threshold is 0 for all 8 reporting units in the daily flash window.
- **POS Tender Variance** = SUM(`pos_s08_tenders.amount`) − SUM(`pos_s08_tickets.amount`); Store 8 records $837.65 across 82 tender rows against $772.03 across 83 ticket rows.
- **Ticket Item Line Gross** = SUM(`pos_s08_ticket_items.amount`); Store 8 totals $795.00 across 185 line records (average ticket item $4.30).

## Status Encodings

| Stored value | Meaning | Counts toward sales flash |
| --- | --- | --- |
| `ZREL` | Released register Z-report daily reconciliation total. | Yes |
| `VOID` | Cancelled receipt transaction in `receipt_voids` (31 system rows). | No |

## Reporting Caveats

- Store 8 (`store_id: 8`) flash net sales is $718.30 across 2 Z-reports, distinct from gross ticket item sales of $795.00 and tender receipts of $837.65.
- All 8 flash stores report `void_count = 0` in the daily extract, despite 31 historical rows existing in `receipt_voids`.
- Store flash rankings place Store 1 highest ($1,275.24), followed by Store 2 ($1,123.57), Store 6 ($790.87), Store 7 ($755.10), Store 8 ($718.30), Store 3 ($696.91), Store 4 ($693.78), and Store 5 ($616.10).
- Operational records for Store 8 POS logs reflect date 2026-08-01 under time zone `America/Los_Angeles`.