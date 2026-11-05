# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | End-of-day register net sales extracted from closed POS Z-reports. |
| Sales Flash | Intraday preliminary revenue report aggregated across stores 1 through 8. |
| Void Count | Total voided ticket transactions aborted prior to payment processing. |
| Register Reconciliation | Day-close alignment of drawer counts to session tender transactions. |

## Bespoke Formulas and Thresholds

- **Store Flash Net Sales** = SUM(`zrel_net_sales`); Store 6 reports 1088.97 against the 8-store flash total of 10,459.04.
- **Store Flash Void Count** = SUM(`void_count`); threshold is 0 across all 8 reporting stores in the flash batch.
- **Store 6 Cumulative Ticket Average** = SUM(`pos_s06_tickets.total`) / COUNT(`pos_s06_tickets.ticket_id`), averaging $11.20 across 1,775 tickets ($19,887.96 total).
- **Drawer Balancing Count** = COUNT(`register_reconciliations.reconciliation_id`); 396 completed register reconciliations across all locations.

## Status Encodings

| Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `ZREL` | Finalized daily Z-report sales total released for flash reporting | Yes |
| `VOID` | Cancelled transaction recorded in `receipt_voids` (330 total rows) | No |
| `RECONCILED` | Closed register balance matching `cash_drawer_counts` (396 rows) | Yes |

## Reporting Caveats

- Flash reporting tables (`view_daily_sales_flash_summary_*`) cover only stores 1 through 8 (8 rows each) and exclude franchise units f01–f12.
- `pos_s06_z_reports` contains 42 session records covering the window 2026-08-01 to 2026-08-21; 2026-08-22 values are interim.
- Customer refunds (40 records totaling $264.00 system-wide) are booked separately from void records and do not increment `void_count`.
- Tender gross amount in `pos_s06_tenders` ($21,169.40 across 1,712 records) exceeds net ticket sales due to tip allocations and tax collections.