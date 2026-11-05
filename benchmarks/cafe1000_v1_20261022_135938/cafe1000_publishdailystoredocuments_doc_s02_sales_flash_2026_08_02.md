# Store s02 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS register daily Z-report reconciliation sales balance. |
| Sales Flash | Immediate day-close aggregation of net revenue and void exceptions. |
| Void Count | Total line or ticket cancellation events recorded for the store reporting window. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`net_amount`) from closed register Z-reports (`pos_s02_z_reports`); Store s02 total is $1,123.57 across 3 Z-reports for 2026-08-01.
- **Store Flash Net Sales** = SUM(`amount`) from `pos_s02_tenders` ($1,118.60 across 120 rows) matched against `pos_s02_tickets` ($1,046.33 across 124 tickets).
- **Void Count** = COUNT(`receipt_voids`) matching store sessions; Store s02 flash threshold is 0.

## Status Encodings

| Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `ZREL` | Reconciled register batch total from terminal Z-reports. | Yes |
| `VOID` | Cancelled transaction recorded in `receipt_voids` or `pos_voids_raw`. | No |
| `SETTLED` | Reconciled shift count entry in `register_reconciliations`. | Yes |

## Reporting Caveats

- `pos_s02_tickets` gross revenue of $1,046.33 across 124 tickets does not equal ZREL net sales ($1,123.57) due to modifier additions and tender adjustments.
- Tender receipts in `pos_s02_tenders` total $1,118.60 over 120 records, reflecting a -$4.97 variance against ZREL net sales ($1,123.57).
- Void count for Store s02 is strictly 0, despite network-wide totals of 13 rows in `pos_voids_raw` and 31 rows in `receipt_voids`.
- Z-reports for Store s02 cover 2026-08-01; operations through simulation cutoff 2026-08-02 15:30:00 require the subsequent flash cycle.