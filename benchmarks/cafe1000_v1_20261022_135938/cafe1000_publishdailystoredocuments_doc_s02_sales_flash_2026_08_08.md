# Store s02 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Flash net sales revenue excluding voids and tax, reported in `view_daily_sales_flash_summary_*`. |
| Void Count | Sum of invalidated transactions captured in `receipt_voids` and `pos_voids_raw`. |
| Z-Report | End-of-day register reconciliation report stored in `pos_s02_z_reports`. |

## 2. Bespoke Metrics

- **Store ZREL Net Sales** = SUM(`pos_ticket_items_raw.price`) − SUM(`pos_discounts_raw.amount`) for non-void tickets; Store 2 flash evaluates to 1494.05.
- **Store Void Count** = COUNT(`receipt_voids.void_id`) grouped by store and date; Store 2 flash evaluates to 0.
- **Store Tender Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.total_amount`); Store s02 totals are $8,206.87 against $7,751.89.

## 3. Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Released revenue transaction posted to daily flash. | Yes |
| `VOID` | Cancelled order in `receipt_voids` (122 rows) or `pos_voids_raw` (101 rows). | No |
| `REFUND` | Customer return logged in `refunds` (16 rows, gross $72.00). | No |

## 4. Reporting Caveats

- Store s02 (`store_id = 2`) flash metrics report `zrel_net_sales` of 1494.05 and `void_count` of 0.
- All 8 tracked stores report `void_count = 0` for the flash reporting period.
- POS archive tables for Store s02 record 877 tickets, 1,855 ticket items, 842 tenders, and 21 Z-reports (2026-08-01 to 2026-08-07).
- Transaction ingestion from registers is subject to unmapped entries logged in `pos_sync_errors` (2 rows).