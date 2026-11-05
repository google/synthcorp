# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | End-of-day released net sales captured during POS register Z-report closure reconciliations. |
| Daily Sales Flash | Daily preliminary revenue and operational audit summarizing store-level sales and void totals. |
| Void Count | Sum of voided transactions or items logged during active register sessions. |

## Metric Formulas

- **ZREL Net Sales** = SUM(`net_sales`) from `pos_z_reports` and register reconciliation records; Store s06 reports 790.87 (across stores 1–8, total is 6,669.87).
- **Void Count** = COUNT(`void_id`) from `pos_voids_raw` within the register session; reported as 0 for Store s06.
- **Tender Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.amount`); s06 registers 71 tenders totaling $730.18 against 75 tickets totaling $696.74.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Z-Report released net sales reconciliation total | Yes |
| `CLOSED` | Register session terminated with balanced counts | Yes |
| `VOID` | Cancelled register ticket or line item | No |

## Reporting Caveats

- Store s06 flash reports 790.87 ZREL net sales, whereas raw table `pos_s06_tickets` logs 75 tickets totaling $696.74 and 168 items totaling $725.00.
- Daily flash reports 0 voids for Store s06 and stores 1–8, despite 13 records logged in `pos_voids_raw` and 31 records in `receipt_voids`.
- Store s06 data reflects exactly 2 register closures recorded in `pos_s06_z_reports` for operational date 2026-08-01.