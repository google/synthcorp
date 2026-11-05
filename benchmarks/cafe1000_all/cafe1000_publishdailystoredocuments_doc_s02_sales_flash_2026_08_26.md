# Store s02 Daily Sales Flash & Reconciliation Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales recognized from POS register closing reports, excluding tax and voids. |
| Void Count | Total voided tickets or lines tracked in `pos_voids_raw` and `receipt_voids`. |
| Flash Summary | Multi-store daily revenue snapshot table (`view_daily_sales_flash_summary_*`). |
| Z-Report | POS end-of-day register closeout batch recorded in `pos_s02_z_reports`. |

## Metric Formulas & Thresholds

- **ZREL Net Sales** = `SUM(zrel_net_sales)` from the daily sales flash view. Store 2 (s02) posts 1665.94 (Estate total: Store 1 = 1984.69, Store 3 = 1088.09, Store 4 = 1021.42, Store 5 = 1302.89, Store 6 = 964.70, Store 7 = 1197.75, Store 8 = 1007.36).
- **Void Count** = `COUNT(*)` from `pos_voids_raw` (348 system rows) or `receipt_voids` (386 system rows); flash reporting reflects `void_count = 0` for all 8 stores.
- **Store 2 Ticket Average** = `SUM(amount)` ÷ `COUNT(ticket_id)` in `pos_s02_tickets`; evaluates to $11.42 ($36,540.45 across 3,199 tickets).
- **Tender-to-Ticket Variance** = `SUM(amount)` in `pos_s02_tenders` ($38,812.25 across 3,091 tenders) minus ticket revenue ($36,540.45).

## Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Reconciled net revenue release from register Z-reports | Yes |
| `VOID` | Cancelled line or ticket reversal in `pos_voids_raw` | No |
| `OPEN` | Unsettled register session in `register_sessions` | No |
| `CLOSED` | Balanced session in `register_reconciliations` | Yes |

## Reporting Caveats

- `pos_s02_z_reports` contains 75 closed records covering 2026-08-01 through 2026-08-25; current day 2026-08-26 remains open as of simulation time 15:30:00.
- Store 2 line items in `pos_s02_ticket_items` total $37,721.25 across 8,296 rows, exceeding ticket revenue ($36,540.45) prior to discounting and tax adjustment.
- All 8 store records in the flash snapshot register `void_count = 0` despite 386 historical entries in `receipt_voids`.
- Enterprise register drawer balancing depends on 468 rows in `cash_drawer_counts` matched to 468 rows in `register_reconciliations` across 24 registers.