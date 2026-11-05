# Store s05 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Realized POS register sales net of voids and item discounts, reported in the daily sales flash. |
| Void Count | Sum of voided transaction records logged in `pos_voids_raw` or `receipt_voids`. |
| Z-Report | Final end-of-day register closure report stored in `pos_z_reports` and `pos_s05_z_reports`. |
| Tender Total | Gross settled payment amount captured in `pos_s05_tenders`. |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `view_daily_sales_flash_summary_*`; Store 5 equals 1014.66 against a network 8-store sum of 9263.43.
- **Void Count** = COUNT(`ticket_id`) from `pos_voids_raw` filtered by `store_id`; Store 5 flash reports 0.
- **POS Gross Ticket Value** = SUM(`total_amount`) from `pos_s05_tickets`; totals $22,627.96 across 1,984 records (average ticket $11.41).
- **POS Tendered Revenue** = SUM(`amount`) from `pos_s05_tenders`; totals $24,031.44 across 1,922 records (average ticket $12.50).

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Realized net sale included in daily sales flash reporting | Yes |
| `VOID` | Cancelled line or ticket recorded in `receipt_voids` (358 rows) | No |
| `REFUND` | Reversal recorded in `refunds` (48 rows, $352.00) | No |

## 4. Reporting Caveats

- Store 5 flash figures (`zrel_net_sales` = 1014.66, `void_count` = 0) represent a single reporting slice within the 2026-08-01 to 2026-08-23 operational window.
- Lifetime store s05 POS activity spans 46 Z-reports in `pos_s05_z_reports` and 5,118 item lines in `pos_s05_ticket_items` ($23,249.20).
- Across all 8 reporting stores, daily flash void counts evaluate to 0 while chain-wide tables track 321 `pos_voids_raw` records.
- Tenders in `pos_s05_tenders` ($24,031.44) exceed gross ticket items ($23,249.20) due to tip allocations and tax collections prior to reconciliation.