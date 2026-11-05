# Store s07 Daily Sales Flash Reference

Operational flash metrics and register reconciliation rules for store s07 (`store_id = 7`) based on the daily sales summary feeds.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales derived directly from terminal Z-reports (`zrel_net_sales`). |
| Void Count | Total count of transactions or items voided prior to tender (`void_count`). |
| Sales Flash | Daily preliminary revenue summary compiled per store before GL posting. |
| Z-Report | End-of-session register reconciliation record from POS terminals (`pos_z_reports`). |

## 2. Bespoke Metrics and Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `view_daily_sales_flash_summary_*`; store 7 reports $1,065.33 (network 8-store total: $8,631.31 across stores 1–8).
- **Daily Void Total** = SUM(`void_count`) from daily flash summaries; threshold is 0 for store 7 and all 8 reporting stores.
- **Tender Variance** = SUM(`pos_s07_tenders.amount`) − SUM(`pos_s07_tickets.amount`); evaluates across 1,058 tenders ($12,148.52) and 1,095 tickets ($11,360.57).
- **Z-Report Batch Ticket Average** = SUM(`pos_s07_tickets.amount`) ÷ COUNT(`pos_s07_tickets.ticket_id`), yielding exactly $10.37 across 1,095 tickets.

## 3. Status and Category Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Final register daily net settlement line | Yes |
| `VOID` | Cancelled pre-settlement line item or ticket | No |
| `REFUND` | Post-tender reversal (24 records enterprise-wide) | No |

## 4. Reporting Caveats

- Flash figures reflect single-day snapshots; store 7 shows $1,065.33 net sales while cumulative table `pos_s07_tickets` contains 1,095 records totalling $11,360.57.
- Store 7 has 26 total Z-reports logged in `pos_s07_z_reports` between 2026-08-01 and 2026-08-13.
- All 8 reporting stores in the flash extract register 0 voids, despite enterprise tables tracking 210 `receipt_voids` and 183 `pos_voids_raw`.
- Enterprise simulation state timestamp is 2026-08-14 15:30:00; flash summaries generated on or after this date exclude unclosed sessions.