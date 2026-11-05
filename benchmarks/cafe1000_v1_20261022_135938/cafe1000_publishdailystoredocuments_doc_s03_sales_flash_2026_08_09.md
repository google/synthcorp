# Store s03 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | End-of-day register net sales captured from POS Z-reports net of discounts before tax. |
| Daily Sales Flash | Preliminary intra-day/daily operational revenue snapshot across corporate stores. |
| Total Void Count | Count of voided transactions or items logged before receipt tender finalization. |
| Register Reconciliation | Day-end verification balancing POS tenders against physical cash drawer counts. |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales** = `SUM(zrel_net_sales)` from `view_daily_sales_flash_summary_2026_08_08`; evaluates to $895.77 for store 3 (fleet total across stores 1–8 is $8,332.00).
- **Void Count** = `COUNT(void_id)` from `pos_voids_raw` / `receipt_voids`; evaluates to 0 for store 3 in the flash summary.
- **Store s03 POS Average Ticket** = `SUM(total_amount) / COUNT(ticket_id)` from `pos_s03_tickets`; evaluates to $9.57 across 643 tickets ($6,154.93 gross).
- **Register Tender Difference** = `SUM(amount)` from `pos_s03_tenders` ($6,552.95 across 617 tenders) minus `SUM(total_amount)` from `pos_s03_tickets` ($6,154.93).

## 3. Status and Record Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Daily Z-report closed register net sales entry | Yes |
| `VOID` | Cancelled ticket item in `receipt_voids` (136 total system rows) | No |
| `REFUND` | Settled return transaction in `refunds` (16 total system rows) | No |

## 4. Reporting Caveats

- Store 3 (s03) daily flash records $895.77 in `zrel_net_sales` and 0 voids; do not substitute with `int_daily_store_sales` ($793.50 across 8 stores on 2026-08-08).
- Historical store s03 POS data in `pos_s03_z_reports` spans 16 reports from 2026-08-01 to 2026-08-08; total ticket item volume is 1,472 items ($6,337.15).
- Reconciliation coverage relies on 162 total rows in `register_reconciliations` and `cash_drawer_counts` through 2026-08-09.
- System-wide daily flash summaries exist for dates 2026-08-01 through 2026-08-09, each containing exactly 8 store records.