# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue derived from closed register sessions matched to POS Z-reports. |
| Void Count | Sum of cancelled items or aborted transactions logged in POS void tables. |
| Daily Sales Flash | Rapid revenue reporting summary materialized across stores 1 through 8. |
| Z-Report | Register reconciliation snapshot stored in `pos_s06_z_reports` (40 rows, 2026-08-01 to 2026-08-20). |

## Metrics & Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from daily flash summaries; Store 6 flash baseline is $1,198.36.
- **Void Count** = COUNT(`void_count`) from POS logs; Store 6 flash baseline is 0.
- **Average Ticket Amount** = `pos_s06_tickets` gross revenue ($18,671.20) ÷ ticket volume (1,692) = $11.03.
- **Tender Variance** = SUM(`pos_s06_tenders.amount`) ($19,869.19) − SUM(`pos_s06_tickets.gross_amount`) ($18,671.20) = $1,197.99.

## Status Encodings

| Stored Value | Meaning | Counts Toward Flash Sales |
| --- | --- | --- |
| `ZREL` | Reconciled net revenue validated against register Z-report. | Yes |
| `VOID` | Aborted transaction or line item (`receipt_voids` total: 316). | No |
| `CLOSED` | Completed register session in `register_reconciliations` (378 rows). | Yes |

## Flash Summary Baselines

| Store ID | ZREL Net Sales ($) | Void Count |
| --- | --- | --- |
| 1 | 1728.79 | 0 |
| 2 | 1841.07 | 0 |
| 3 | 984.92 | 0 |
| 4 | 1041.50 | 0 |
| 5 | 1299.16 | 0 |
| 6 | 1198.36 | 0 |
| 7 | 885.26 | 0 |
| 8 | 1244.52 | 0 |

## Reporting Caveats

- Flash summary views (`view_daily_sales_flash_summary_*`) monitor stores 1–8 exclusively; store 6 corresponds to Store s06.
- While enterprise `receipt_voids` holds 316 rows, all 8 stores in this daily flash record exactly 0 voids.
- Store 6 register reconciliation spans 40 `pos_s06_z_reports` through 2026-08-20; do not project beyond this window.
- `pos_s06_tenders` ($19,869.19 across 1,632 tenders) exceeds ticket totals ($18,671.20) due to tips and tax remittances.