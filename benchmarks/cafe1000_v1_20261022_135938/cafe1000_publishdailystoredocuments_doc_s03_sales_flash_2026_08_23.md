# Store s03 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Final revenue-effective sales after discounts and voids, validated against register Z-reports. |
| Daily Sales Flash | Preliminary end-of-day sales summary table generated across stores 1 through 8 (`view_daily_sales_flash_summary_*`). |
| Void Count | Total annulled items or transactions logged in POS before reconciliation (`void_count`). |
| Z-Report | Terminal register session closing record (`pos_s03_z_reports`) used for tender balancing. |

## 2. Bespoke Metrics & Thresholds

- **Store s03 ZREL Net Sales** = SUM(`pos_ticket_items_raw.amount`) − SUM(`pos_discounts_raw.amount`); Store 3 flash reports $1,389.01 against the 8-store flash aggregate of $10,709.43.
- **Store s03 Total Void Count** = COUNT(`pos_voids_raw.ticket_id`) per store day; baseline flash reports 0 voids for Store 3 (and 0 across all 8 flash stores).
- **Ticket Tender Difference** = SUM(`pos_s03_tenders.amount`) ($21,124.11 across 1,718 rows) − SUM(`pos_s03_tickets.total_amount`) ($19,946.82 across 1,785 rows); variance is $1,177.29.
- **Drawer Reconciliation Target** = SUM(`cash_drawer_counts.actual_amount`) − SUM(`register_reconciliations.expected_amount`); evaluated across 414 register reconciliation records.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Reconciled revenue-effective register transaction | Yes |
| `COMPLETED` | Standard settled ticket (`pos_s03_tickets`) | Yes |
| `VOID` | Voided line item or ticket session (`receipt_voids`) | No |
| `REFUND` | Settled return transaction (`refunds`, 40 network rows) | No |

## 4. Reporting Caveats

- `view_daily_sales_flash_summary_2026_08_23` covers exactly 8 stores; Store 3 ranks third in net sales at $1,389.01 (behind Store 2 at $1,815.30 and Store 1 at $1,728.65).
- Store s03 operational window spans 2026-08-01 through 2026-08-22 with 44 Z-reports logged; flash tables run through timestamp 2026-08-23 15:30:00.
- While the daily sales flash records 0 voids for Store 3 on this flash run, the centralized `receipt_voids` table contains 345 historical voids and `pos_voids_raw` contains 306 rows.
- Store s03 POS item gross sales total $20,513.00 across 4,546 line items, with an average line item amount of $4.51.