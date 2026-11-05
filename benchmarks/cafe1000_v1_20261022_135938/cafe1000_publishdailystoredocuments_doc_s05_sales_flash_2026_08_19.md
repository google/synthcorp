# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from register Z-reports after item discounts and line cancellations. |
| Daily Sales Flash | Preliminary store-level operational revenue snapshot across corporate stores 1 through 8. |
| Register Reconciliation | Session balancing event aligning physical drawer counts with recorded POS tender totals. |
| Void Count | Total number of invalidated transaction tickets or items logged prior to session settlement. |

## Bespoke Metric Formulas

- **Flash Net Sales** = SUM(`zrel_net_sales`) from daily flash summaries; Store 5 evaluates to 1130.53 across the reporting cycle.
- **Session Void Count** = COUNT(`void_id`) from `receipt_voids` / `pos_voids_raw`; Store 5 records exactly 0 in the flash payload.
- **Ticket Average** = SUM(`gross_amount`) / COUNT(`ticket_id`) from `pos_s05_tickets`; Store 5 averages $10.68 ($16,196.37 total across 1,516 tickets).
- **Tender Realization** = SUM(`tender_amount`) from `pos_s05_tenders`; Store 5 totals $17,149.53 across 1,465 records (average $11.71).

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Reconciled net revenue from finalized Z-report session | Yes |
| `CLOSED` | Balanced session in `register_reconciliations` (342 total rows) | Yes |
| `VOID` | Cancelled order line or receipt in `receipt_voids` (286 total rows) | No |
| `REFUND` | Settled transaction reversal logged in `refunds` (32 total rows) | No |

## Reporting Caveats

- Flash reporting for Store 5 (1,130.53 net sales, 0 voids) aligns with network flash totals spanning stores 1 through 8 (store 1: 1512.43, store 2: 1437.13, store 3: 954.04, store 4: 894.99, store 6: 1147.75, store 7: 1017.34, store 8: 1136.80).
- POS station s05 logging comprises 36 Z-reports in `pos_s05_z_reports` covering 2026-08-01 through 2026-08-18.
- Global system voids contain 253 records in `pos_voids_raw` and 286 in `receipt_voids`, but store flash registers zero active voids for the period.
- Operational reconciliations in `register_reconciliations` cover 342 sessions from 2026-08-01 through 2026-08-19.