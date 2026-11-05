# Store s03 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Net sales revenue release cleared through register reconciliation. |
| Daily Sales Flash | Store-level flash reporting net sales and void counts across stores 1 through 8. |
| Register Reconciliation | Session-end balancing across POS tenders, cash drawer counts, and register sessions. |
| Void Count | Tally of cancelled ticket operations logged prior to transaction settlement. |

## Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `view_daily_sales_flash_summary_*`; Store 3 (`store_id = 3`) reports 861.34.
- **Total Void Count** = SUM(`void_count`) from `view_daily_sales_flash_summary_*`; Store 3 reports 0.
- **POS S03 Average Ticket** = SUM(`amount`) / COUNT(`ticket_id`) from `pos_s03_tickets` ($10,969.19 across 1,056 tickets = $10.39).

## Status Encodings

| Stored Value | Meaning | Counts toward Net Sales |
| --- | --- | --- |
| `ZREL` | Realized net sales cleared for flash reporting | Yes |
| `VOID` | Voided transaction logged in POS | No |

## Reporting Caveats

- In the 8-store flash dataset, Store 3 records `zrel_net_sales` of 861.34 and `void_count` of 0 against the group total across stores 1–8.
- POS operational history for Store s03 spans 2026-08-01 through 2026-08-13 across 26 `pos_s03_z_reports`, 1,056 `pos_s03_tickets`, and 1,015 `pos_s03_tenders`.
- Daily sales flash summary tables (`view_daily_sales_flash_summary_2026_08_01` through `view_daily_sales_flash_summary_2026_08_14`) contain exactly 8 rows each.
- System-wide reconciliation integrity depends on 252 rows in `register_reconciliations`, matching 252 `register_sessions` and 252 `cash_drawer_counts`.