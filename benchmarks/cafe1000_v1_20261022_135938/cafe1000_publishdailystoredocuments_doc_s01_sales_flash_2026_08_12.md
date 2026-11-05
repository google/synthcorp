# Store s01 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Reconciled register sales from Z-reports net of discounts and line voids. |
| Total Void Count | Count of voided items or cancelled tickets during register sessions. |
| Daily Sales Flash | Daily preliminary revenue extraction across reporting store units s01–s08. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) aggregated per `store_id`; Store 1 evaluates to $1,319.08.
- **Total Void Count** = SUM(`void_count`) from register events; evaluates to 0 across all 8 flash stores.
- **POS Ticket Average** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s01_tickets` ($14,730.84 ÷ 1,444 = $10.20).
- **Tender-to-Ticket Ratio** = COUNT(`pos_s01_tenders`) ÷ COUNT(`pos_s01_tickets`) (1,400 ÷ 1,444 = 0.969).

## Status and Store Flash Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `store_id = 1` | Store s01 flash ($1,319.08 ZREL net sales, 0 voids) | Yes |
| `store_id = 2` | Store s02 flash ($1,381.66 ZREL net sales, 0 voids) | Yes |
| `store_id = 3` | Store s03 flash ($906.06 ZREL net sales, 0 voids) | Yes |
| `store_id = 4` | Store s04 flash ($1,142.70 ZREL net sales, 0 voids) | Yes |
| `store_id = 5` | Store s05 flash ($868.04 ZREL net sales, 0 voids) | Yes |
| `store_id = 6` | Store s06 flash ($1,021.79 ZREL net sales, 0 voids) | Yes |
| `store_id = 7` | Store s07 flash ($861.23 ZREL net sales, 0 voids) | Yes |
| `store_id = 8` | Store s08 flash ($1,073.03 ZREL net sales, 0 voids) | Yes |

## Reporting Caveats

- Flash reports state 0 voids for stores 1–8, though the database logs 181 `receipt_voids` and 157 `pos_voids_raw` overall.
- Store s01 reconciliation history contains 33 `pos_s01_z_reports` spanning 2026-08-01 through 2026-08-11.
- `pos_s01_tenders` gross amount ($15,730.92) exceeds `pos_s01_tickets` gross amount ($14,730.84) due to multi-tender transactions and tips.
- Across reporting stores, Store 7 has the lowest flash revenue ($861.23) and Store 2 has the highest ($1,381.66).