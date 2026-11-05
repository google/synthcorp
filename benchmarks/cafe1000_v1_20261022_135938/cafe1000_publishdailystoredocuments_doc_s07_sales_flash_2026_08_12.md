# Store s07 Daily Sales Flash Reference

Operational revenue flash and register reconciliation reference for Store s07 (`store_id = 7`) and peer retail locations.

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Rapid preliminary daily performance snapshot aggregated per store from `view_daily_sales_flash_summary_*`. |
| ZREL Net Sales | Net register sales released from finalized daily POS settlement reports (`pos_z_reports`). |
| Void Count | Sum of cancelled transactions recorded in POS raw void logs before cash reconciliation. |

## Metric Formulas

- **Flash Net Sales** = SUM(`zrel_net_sales`) by `store_id` (Store 7: $861.23; network total across stores 1–8: $8,571.59; individual stores: s01 $1,319.08, s02 $1,381.66, s03 $906.06, s04 $1,142.70, s05 $868.04, s06 $1,021.79, s07 $861.23, s08 $1,073.03).
- **Flash Void Count** = SUM(`void_count`) per store; evaluates to 0 across all 8 reporting stores in current daily flash views.
- **Store s07 Average Ticket** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets` ($9,474.91 ÷ 933 tickets = $10.16).
- **Store s07 Tender Reconciliation** = SUM(`tender_amount`) from `pos_s07_tenders` ($10,148.12 across 904 records).

## Status Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `ZREL` | Z-Report Released: finalized register reconciliation batch. | Yes |
| `OPEN` | Active register session in `register_sessions` (216 total rows). | No |
| `VOID` | Voided line item or ticket in `pos_voids_raw` (157 rows). | No |
| `REFUND` | Processed customer return in `refunds` (24 rows, $104.00). | No |

## Reporting Caveats

- Flash reports indicate 0 voids for Store 7, but system-wide tables hold 181 rows in `receipt_voids` and 157 in `pos_voids_raw`.
- Store 7 cumulative POS tickets (`pos_s07_tickets`: 933 rows, $9,474.91 gross) span 2026-08-01 through 2026-08-11 across 22 Z-reports in `pos_s07_z_reports`.
- Tender totals ($10,148.12 in `pos_s07_tenders`) exceed ticket net sales ($9,474.91) due to sales tax and tip pool collection.
- Flash reporting views (`view_daily_sales_flash_summary_2026_08_01` through `2026_08_12`) maintain exactly 8 rows per daily snapshot, covering store IDs 1 through 8.