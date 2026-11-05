# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Reconciled net revenue from `pos_z_reports` after voids and discounts. |
| Sales Flash | Daily summary in `view_daily_sales_flash_summary_2026_08_01` (8 store rows). |
| Register Reconciliation | End-of-day register balancing pairing `register_reconciliations` with `cash_drawer_counts`. |
| Ticket Void | Cancelled transactions logged in `pos_voids_raw` or `receipt_voids`. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from flash views; Store 5 evaluates to 616.10.
- **Void Count** = COUNT(`void_count`) from daily flash records; Store 5 reports 0 voids (all 8 network stores report 0).
- **Ticket Gross Variance** = SUM(`total_amount`) in `pos_s05_tickets` ($900.79 across 102 rows) minus `zrel_net_sales` ($616.10).
- **Register Settlement Total** = SUM(`amount`) in `pos_s05_tenders` ($918.95 across 94 rows).

## Status Encodings

| Stored value | Meaning | Counts toward flash revenue |
| --- | --- | --- |
| `ZREL` | Finalized daily Z-report figure (15 total rows in `pos_z_reports`). | Yes |
| `VOID` | Cancelled record (13 rows in `pos_voids_raw`, 31 in `receipt_voids`). | No |
| `CLOSED` | Balanced register drawer session (36 rows in `register_sessions`). | Yes |

## Reporting Caveats

- Store 5 daily sales flash records $616.10 net sales against $900.79 in raw `pos_s05_tickets` due to Z-report processing windows.
- Total `void_count` is 0 in the flash report despite 13 raw rows in `pos_voids_raw` across the estate.
- Two Z-reports exist for Store 5 (`pos_s05_z_reports` volume = 2) for the 2026-08-01 business day.
- Tender settlements in `pos_s05_tenders` ($918.95) exceed raw ticket totals ($900.79) by $18.16 prior to final audit reconciliation.