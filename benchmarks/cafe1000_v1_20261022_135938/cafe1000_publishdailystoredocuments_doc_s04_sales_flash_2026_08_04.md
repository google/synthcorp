# Store s04 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | End-of-day register reading recording finalized net revenue from register session closeouts. |
| Daily Sales Flash | Fast-closing preliminary revenue report aggregated across stores prior to final GL journalization. |
| Ticket Void | Cancelled item or transaction logged before tender execution; tracked via POS void events. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) derived from daily Z-report session reconciliations. Store 4 (`store_id = 4`) flash net sales is $757.80.
- **Total Void Count** = COUNT(`void_count`) per register batch. All 8 reporting stores currently evaluate to 0 in the flash summary.
- **Store 4 POS Gross Ticket Average** = SUM(`pos_s04_tickets.amount`) ÷ COUNT(`pos_s04_tickets.id`), evaluating to $9.81 across 251 tickets totaling $2,461.30.
- **Tender Variance Baseline** = SUM(`pos_s04_tenders.amount`) − SUM(`pos_s04_tickets.amount`), checking $2,592.01 tender volume across 235 tenders against $2,461.30 ticket gross.

## Status and Encoding Standards

| Stored value | Meaning | Counts in Sales Flash |
| --- | --- | --- |
| `ZREL` | Reconciled register batch closed via POS Z-report. | Yes |
| `ACTIVE` | Unreconciled or open shift session in `register_sessions`. | No |
| `VOID` | Cancelled order or line logged in POS void records. | Excluded from Net Sales |

## Reporting Caveats

- Store 4 flash net sales ($757.80) captures Z-report summaries, differing from cumulative raw tickets ($2,461.30 across 251 tickets) and raw items ($2,532.50 across 582 items).
- All 8 flash store entries list `void_count = 0`, whereas systemwide raw void tables log 60 `receipt_voids` and 41 `pos_voids_raw`.
- Store s04 has 6 recorded `pos_s04_z_reports` spanning 2026-08-01 through 2026-08-03; current database simulation cutoff is 2026-08-04 15:30:00.