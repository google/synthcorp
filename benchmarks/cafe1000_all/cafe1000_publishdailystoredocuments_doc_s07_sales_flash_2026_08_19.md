# Store s07 Daily Sales Flash Reference

Operational metrics for Store 7 (s07) flash reporting and POS reconciliation across the active operational window (2026-08-01 to 2026-08-18).

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS Z-report released net sales total finalized at register drawer close. |
| Daily Sales Flash | Same-day operational revenue summary compiled across stores s01–s08 prior to GL posting. |
| Register Void | Item or ticket cancelled prior to tender completion; tracked in `receipt_voids`. |

## Metric Formulas and Thresholds

- **Store ZREL Net Sales** = SUM(`net_sales`) from `pos_z_reports` for `store_id = 7`; reports at $1,017.34.
- **Total Void Count** = COUNT(`void_id`) from `receipt_voids` / `pos_voids_raw` for register sessions; Store 7 reports 0.
- **Store POS Average Ticket** = SUM(`gross_amount`) / COUNT(`ticket_id`) from `pos_s07_tickets`; runs at $10.60 across 1,510 tickets ($15,999.52 gross).
- **Tender Realization** = SUM(`tender_amount`) from `pos_s07_tenders`; records $17,029.71 across 1,457 tender rows.

## Status Encodings

| Stored value | Meaning | Included in Flash |
| --- | --- | --- |
| `ZREL` | Released register session net sales ($1,017.34 on flash). | Yes |
| `CLOSED` | Balanced register reconciliation across 36 store Z-reports. | Yes |
| `VOID` | Cancelled register ticket (0 events logged for Store 7 flash). | No |

## Reporting Caveats

- Flash figures reflect single-day snapshots; cumulative Store 7 totals span 1,510 tickets and 3,646 item lines across 36 Z-reports.
- Enterprise daily sales flash covers 8 locations (s01 at $1,512.43 down to s04 at $894.99); Store 7 stands at $1,017.34 with 0 voids.
- Tender settlements ($17,029.71) exceed ticket gross ($15,999.52) due to tips and tax; never substitute tender gross for ZREL net sales.
- Final register audit requires cross-checking against the 342 enterprise rows in `register_reconciliations`.