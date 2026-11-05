# Store s01 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Flash revenue metric calculated post-discount and pre-tax for released POS tickets. |
| Void Count | Total unfulfilled transactions or lines cancelled prior to tender completion. |
| Z-Report | Final end-of-day register closing audit record generated per session in `pos_z_reports`. |
| Flash Summary | Daily store-level operational rollup stored in `view_daily_sales_flash_summary_*`. |

## 2. Bespoke Metrics & Formulas

- **Flash Net Sales (Store s01)** = SUM(`pos_s01_ticket_items.amount`) − SUM(`pos_discounts_raw.amount`) for tickets with status `ZREL`; reads $1,726.55 (network store flash total: $10,459.59 across stores 1–8).
- **Daily Void Count** = COUNT(`receipt_voids.void_id`); reads 0 voids for Store s01 in the flash snapshot against 330 database-wide voids.
- **Ticket Gross Yield** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`); baseline is $11.11 ($30,402.94 total gross across 2,737 tickets).
- **Z-Report Reconciliation Discrepancy** = ABS(SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_z_reports.amount`)); target threshold is $0.00 across 63 closed Z-reports.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Released revenue transaction posted to sales flash | Yes |
| `VOID` | Cancelled line item or transaction (`pos_voids_raw`) | No |
| `RECONCILED` | Register drawer balanced in `register_reconciliations` | Yes |
| `UNPAID` | Active session ticket awaiting payment | No |

## 4. Reporting Caveats

- Flash reporting tables `view_daily_sales_flash_summary_*` only include stores 1 through 8 (Store 1: $1,726.55, Store 2: $1,798.90, Store 3: $1,058.28, Store 4: $1,153.87, Store 5: $1,234.55, Store 6: $1,088.97, Store 7: $1,400.35, Store 8: $998.13; all reporting 0 voids).
- Store s01 operational history contains 2,737 tickets ($30,402.94 gross), 6,910 ticket items ($31,312.50), and 2,655 tenders ($32,430.36) spanning 2026-08-01 through 2026-08-21.
- Franchise daily reports (`franchise_daily_sales_reports`: 252 rows, $14,688.00 gross) reside in separate tables and do not feed the corporate POS flash summaries.
- Register reconciliations count 396 total sessions, while table `receipt_voids` holds 330 entries and `pos_voids_raw` holds 297 entries.