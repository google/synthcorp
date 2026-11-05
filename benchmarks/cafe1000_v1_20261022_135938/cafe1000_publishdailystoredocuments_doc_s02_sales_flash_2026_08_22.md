# Store s02 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Reconciled register net revenue extracted from POS daily Z-reports. |
| Void Count | Total count of voided ticket lines or transactions logged prior to tender. |
| Daily Sales Flash | Daily preliminary store revenue summary view across stores 1 through 8. |

## Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `view_daily_sales_flash_summary_2026_08_22`; Store 2 is $1,798.90 (network total across all 8 stores is $10,459.50).
- **Void Count** = SUM(`void_count`) from `view_daily_sales_flash_summary_2026_08_22`; Store 2 is 0.
- **Average Ticket Amount** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s02_tickets`; Store 2 averages $11.02 across 2,676 tickets ($29,485.75 gross revenue).
- **Average Item Price** = SUM(`item_amount`) ÷ COUNT(`item_id`) from `pos_s02_ticket_items`; Store 2 averages $4.53 across 6,712 items ($30,428.30 gross line total).

## Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | End-of-day register sales release recorded in POS Z-reports. | Yes |
| `VOID` | Cancelled line item or transaction logged in `receipt_voids`. | No |
| `CLOSED` | Reconciled register session in `register_reconciliations` (396 rows). | Yes |

## Reporting Caveats

- Store s02 historical operational window spans 2026-08-01 through 2026-08-21 across 63 Z-reports in `pos_s02_z_reports`.
- Tender volume for Store 2 reaches $31,283.68 across 2,582 tender rows in `pos_s02_tenders`, exceeding ticket sales due to multi-tender splits and tips.
- Flash summaries report 0 voids for Store 2 on 2026-08-22, whereas enterprise-wide void activity accounts for 330 rows in `receipt_voids` and 297 rows in `pos_voids_raw`.
- As of simulation timestamp 2026-08-22 15:30:00, daily flash records reflect in-progress register reconciliation across 402 register sessions.