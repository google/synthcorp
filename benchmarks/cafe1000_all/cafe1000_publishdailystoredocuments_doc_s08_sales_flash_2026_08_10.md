# Store s08 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales released and finalized from register Z-reports (`zrel_net_sales`). |
| Void Count | Number of voided transaction records logged during shift (`void_count`). |
| Daily Sales Flash | Daily summary report across stores 1–8 derived from register reconciliations. |

## Metrics

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from daily flash summaries; Store 8 posts $901.21 (network total across stores 1–8 is $8,815.75).
- **Total Void Count** = SUM(`void_count`); posts 0 across all stores 1–8 in the daily flash table.
- **Store 8 POS Gross Ticket Average** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s08_tickets` ($7,685.78 ÷ 802 = $9.58).
- **Store 8 Tender Capture** = SUM(`tender_amount`) from `pos_s08_tenders` across 776 records ($8,203.15 total, average $10.57).

## Status Encodings

| Stored Value | Meaning | Counts Toward Sales Flash |
| --- | --- | --- |
| `ZREL` | Finalized register daily closure release | Yes |
| `VOID` | Cancelled line item or transaction record | No |

## Reporting Caveats

- Store 8 flash net sales ($901.21) reconcile against 18 Z-reports in `pos_s08_z_reports` covering 2026-08-01 to 2026-08-09.
- Flash `void_count` is 0 for stores 1–8 despite 151 cumulative `receipt_voids` in the core database.
- Store 8 captured tenders ($8,203.15 across 776 tenders) exceed ticket gross totals ($7,685.78 across 802 tickets) due to tip and fee variances.
- Corporate daily store flash reports exclude the 108 records from `franchise_daily_sales_reports` ($6,288.00 total).