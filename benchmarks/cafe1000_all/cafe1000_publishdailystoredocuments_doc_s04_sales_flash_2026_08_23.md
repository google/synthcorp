# Store s04 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Fast intraday or end-of-day revenue snapshot aggregated across stores prior to final GL post. |
| ZREL Net Sales | Net revenue recognized from completed register transactions on terminal Z-reports (`pos_z_reports`). |
| Void Count | Total count of cancelled or voided POS line items/tickets (`pos_voids_raw`, `receipt_voids`). |
| POS Register Session | Operational register shift cycle reconciled against drawer counts (`register_reconciliations`). |

## Bespoke Metric Formulas

- **Flash Net Sales** = SUM(`zrel_net_sales`) per store; Store 4 (s04) recorded $1,113.60 across its daily reporting window.
- **Store Flash Void Count** = COUNT(`void_count`) per `store_id`; Store 4 recorded 0 voids during the flash cycle.
- **Flash Benchmark Variance** = (`zrel_net_sales` - target); Store 4 generated $1,113.60 against network range $997.65 (Store 8) to $1,815.30 (Store 2).
- **POS Tender Reconciliation Balance** = SUM(`pos_s04_tenders.amount`) - SUM(`pos_s04_tickets.total_amount`), comparing $21,763.94 in tenders against $20,596.92 across 1,841 tickets.

## Status Encodings

| Stored Value | Meaning | Counts Toward Sales Flash |
| --- | --- | --- |
| `ZREL` | Standard released net revenue line item | Yes |
| `COMPLETED` | Fully tendered ticket in `pos_s04_tickets` (1,841 records) | Yes |
| `VOID` | Voided line item or session cancellation (`receipt_voids`: 345 total) | No |
| `REFUND` | Customer refund transaction (`refunds`: 40 total, $264.00) | No |

## Reporting Caveats

- `pos_s04_z_reports` contains 44 reconciliation rows between 2026-08-01 and 2026-08-22; flash summaries reflect intraday cuts before monthly close.
- Network void counts in the daily snapshot report 0 for all stores 1 through 8 despite 306 lifetime raw POS voids in `pos_voids_raw`.
- Ticket-level gross revenue for Store 4 totals $20,596.92 across 1,841 tickets (avg $11.19), while 4,696 items total $21,216.70.
- All timestamps and store hours operate strictly within `America/Los_Angeles`.