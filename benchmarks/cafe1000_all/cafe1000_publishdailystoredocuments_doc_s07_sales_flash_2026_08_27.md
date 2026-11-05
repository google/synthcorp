# Store s07 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| Flash Net Sales | POS reported net sales (`zrel_net_sales`) aggregated per store prior to end-of-day audit. |
| Total Voids | Count of aborted or line-voided ticket transactions (`void_count`) recorded in the register session. |
| Store s07 | Store entity corresponding to `store_id = 7`. |

## Metrics & Formulas

- **Store Daily Net Sales** = `zrel_net_sales` from `view_daily_sales_flash_summary_YYYY_MM_DD` for a given `store_id`. For Store s07 (`store_id = 7`), flash net sales is $1,282.91.
- **Store Flash Void Count** = `void_count` from `view_daily_sales_flash_summary_YYYY_MM_DD`. For Store s07, flash void count is 0.
- **Total Network Flash Sales (8 Stores)** = SUM(`zrel_net_sales`) across `store_id` 1 through 8 = $10,286.72 ($1,501.42 + $1,950.34 + $1,272.29 + $1,083.50 + $1,071.85 + $1,037.41 + $1,282.91 + $1,077.03).
- **Network Flash Void Total** = SUM(`void_count`) across `store_id` 1 through 8 = 0.

## Store Daily Flash Summary Reference

| Store ID | Stored `zrel_net_sales` | Stored `void_count` | Included in Network Flash |
| --- | --- | --- | --- |
| 1 | $1,501.42 | 0 | Yes |
| 2 | $1,950.34 | 0 | Yes |
| 3 | $1,272.29 | 0 | Yes |
| 4 | $1,083.50 | 0 | Yes |
| 5 | $1,071.85 | 0 | Yes |
| 6 | $1,037.41 | 0 | Yes |
| 7 (s07) | $1,282.91 | 0 | Yes |
| 8 | $1,077.03 | 0 | Yes |

## Reporting Caveats

- `pos_s07_tickets` contains 2,193 tickets totaling $25,312.84 ($11.54 avg ticket), while `pos_s07_tenders` records $26,905.46 across 2,114 transactions; daily flash figures represent point-in-time intraday extracts and do not match total historical tables.
- Table `pos_s07_z_reports` records 52 Z-reports; flash summaries precede Z-report closeout reconciliation.
- Store s07 item-level detail resides in `pos_s07_ticket_items` (5,722 rows, $26,037.80 gross revenue at $4.55 average).
- All 8 stores report `void_count = 0` in flash summary snapshots despite 400 total voids in `receipt_voids` across the full simulation window.