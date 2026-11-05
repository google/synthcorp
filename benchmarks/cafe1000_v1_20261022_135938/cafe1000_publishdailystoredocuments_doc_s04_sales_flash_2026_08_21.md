# Store s04 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized upon register session closure and Z-report generation. |
| Total Void Count | Number of void transactions posted in POS registers during the reporting cycle. |
| Daily Sales Flash | Preliminary intra-day and end-of-day store revenue rollup prior to accounting reconciliation. |

## Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = `SUM(zrel_net_sales)` aggregated by `store_id` from POS register settlements; Store 4 target is 1041.50.
- **Void Count** = `COUNT(void_id)` sourced from `receipt_voids` (316 system rows) and `pos_voids_raw` (283 system rows); daily flash threshold for Store 4 is 0.
- **Average Store s04 Ticket** = `SUM(gross_amount)` / `COUNT(ticket_id)` from `pos_s04_tickets`; Store s04 totals $18,321.95 across 1,676 tickets, averaging $10.93.
- **Store s04 Tender Coverage** = `pos_s04_tenders` total gross of $19,381.90 across 1,605 records, averaging $12.08 per tender transaction.

## Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `ZREL` | Closed and reconciled register report release | Yes |
| `VOID` | Cancelled line item or invalidated transaction | No |

## Reporting Caveats

- Store 4 (`store_id = 4`) reports `zrel_net_sales` of 1041.50 and `void_count` of 0 in the daily sales flash summary.
- Combined network flash across all 8 stores totals $10,223.58 net sales (Store 1: $1,728.79, Store 2: $1,841.07, Store 3: $984.92, Store 4: $1,041.50, Store 5: $1,299.16, Store 6: $1,198.36, Store 7: $885.26, Store 8: $1,244.52), all with 0 voids.
- Store s04 operational history spans 40 register closures in `pos_s04_z_reports` and 4,185 item lines in `pos_s04_ticket_items` ($18,873.25 gross).
- Flash metrics reflect point-in-time register totals and precede General Ledger payment posting reconciliations.