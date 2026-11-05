# Store s02 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Released net sales reported via register POS Z-report summaries. |
| Sales Flash | Daily preliminary revenue extract across stores 1 through 8. |
| Void Count | Total count of voided line items or tickets prior to tender finalization. |
| Reconciliation | Register session balancing between tenders collected and closed drawer totals. |

## Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) from `pos_s02_z_reports` (or `pos_z_reports` filtered by `store_id = 2`). Store s02 flash value is $1471.53.
- **Total Void Count** = COUNT(`ticket_id`) from `pos_voids_raw` filtered by `store_id = 2`. Flash threshold count is 0.
- **Flash Ticket Average** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s02_tickets`; historical average benchmark is $9.63 across 1263 tickets.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Finalized daily Z-report net revenue | Yes |
| `CLOSED` | Balanced register session in `register_sessions` | Yes |
| `VOID` | Cancelled item in `receipt_voids` / `pos_voids_raw` | No |
| `REFUND` | Post-tender reversal in `refunds` | No |

## Reporting Caveats

- Store s02 flash figures report $1471.53 in ZREL net sales and 0 voids; cumulative store activity spans 1,263 tickets and 30 Z-reports between 2026-08-01 and 2026-08-10.
- Network daily flash covers 8 stores totaling 0 voids: Store 1 ($1485.68), Store 2 ($1471.53), Store 3 ($1111.10), Store 4 ($858.73), Store 5 ($1065.28), Store 6 ($1068.03), Store 7 ($1047.77), and Store 8 ($1011.83).
- Flash revenue aggregates raw POS Z-reports before bank clearing; external settlements reconcile through 198 rows in `register_reconciliations`.
- Transactions recorded after drawer closing cutoffs roll into the next business date's Z-report batch.