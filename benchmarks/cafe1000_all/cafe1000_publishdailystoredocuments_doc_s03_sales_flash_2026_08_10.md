# Store s03 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue released from register daily reconciliation, reflecting completed sales net of discounts and voids. |
| Daily Sales Flash | Preliminary day-close snapshot across stores 1 through 8 compiled in `view_daily_sales_flash_summary_YYYY_MM_DD`. |
| POS Z-Report | Final end-of-day register audit record (`pos_s03_z_reports`) certifying shift closure. |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from daily sales flash views; Store 3 records 873.50.
- **Void Count** = SUM(`void_count`) from `view_daily_sales_flash_summary_*`; Store 3 flash records 0 voids.
- **Ticket Average** = Gross `total_amount` ÷ COUNT(`ticket_id`); Store 3 historical POS tickets total 723 records with $7,090.34 gross amount (average ticket $9.81).
- **Modifier Contribution** = SUM(`modifier_amount`) from `pos_modifiers_raw`; system-wide modifiers add $8,947.75 across 11,663 lines.

## 3. Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `ZREL` | Reconciled and released register net revenue. | Yes |
| `VOID` | Cancelled order or voided line item in `receipt_voids` (151 records). | No |

## 4. Reporting Caveats

- Flash reporting for Store 3 tracks 873.50 in `zrel_net_sales` with 0 voids; cumulative store history reflects 18 Z-reports from 2026-08-01 through 2026-08-09.
- POS ticket items for Store 3 total 1,686 ($7,316.25 gross) and tender payments total 692 ($7,524.91 gross); tenders exceed ticket totals due to split tips and payment adjustments.
- Daily flash reports evaluate exactly 8 store locations (store IDs 1–8), where Store 3 posts the minimum daily flash value (873.50 vs Store 1 top of 1453.52).
- Flash rows generate prior to nightly `stg_pos_z_reports` ETL; unposted register sessions remain in `register_sessions` (180 rows).