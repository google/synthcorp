# Store s04 Daily Sales Flash Reference

Operational reporting reference for Store s04 (`store_id = 4`) daily sales flash and register reconciliations.

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Daily operational summary reporting preliminary net sales and void counts per store before final ledger close. |
| ZREL Net Sales | Revenue recognized from settled point-of-sale register sessions (`pos_z_reports`) excluding tax, refunds, and voided tickets. |
| Void Count | Total number of line-level or ticket-level cancellations recorded prior to settlement (`void_count`). |
| Register Reconciliation | Day-end verification balancing physical drawer counts against POS system tenders (`register_reconciliations`). |

## Bespoke Metric Formulas & Targets

- **Store s04 ZREL Net Sales**: Stored directly as `zrel_net_sales = 970.54` for `store_id = 4` across 609 tickets in `pos_s04_tickets` ($5,798.54 gross).
- **Store s04 Void Count**: Stored directly as `void_count = 0` for `store_id = 4` in the daily flash summary.
- **Network Gross Average Ticket**: Calculated as `SUM(gross_revenue) / SUM(volume)` across `pos_s04_tickets`, yielding $9.52 per ticket.
- **Tender Reconciliation Variance**: Calculated as `pos_s04_tenders` total ($6,079.83 across 572 records) minus settled ticket totals; must balance within $0.00 threshold during end-of-day register balancing.

## Status Encodings

| Stored Value | Meaning | Counts in ZREL Net Sales |
| --- | --- | --- |
| `ZREL` | Settled register transaction released to general ledger accounting. | Yes |
| `COMPLETED` | Fully tendered ticket without voids or open balances. | Yes |
| `VOID` | Cancelled transaction; tracked in `void_count` and excluded from revenue. | No |
| `REFUND` | Processed customer return; deducted from gross daily totals. | No |

## Reporting Caveats

- Store s04 generated exactly 970.54 in `zrel_net_sales` with 0 voids; do not substitute network average sales ($1,138.85 across all 8 flash stores).
- Flash metrics reflect point-of-sale register data (`pos_s04_tickets`, 14 `pos_s04_z_reports`); they exclude third-party delivery dispatch adjustments (`dd_adjustments`, `ue_disputes`).
- Timestamp cutoff occurs strictly at local register close (`America/Los_Angeles`); cross-midnight transactions post to the following business date.