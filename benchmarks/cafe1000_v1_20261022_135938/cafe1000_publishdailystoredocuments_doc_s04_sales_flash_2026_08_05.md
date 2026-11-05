# Store s04 Daily Sales Flash Reference

Operational tracking across store network (stores 1–8) focusing on store s04 (`store_id = 4`), covering 2026-08-01 through 2026-08-05.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue derived from daily POS register settlements (`pos_z_reports`) after discounts and returns. |
| Total Void Count | Count of voided line transactions or aborted tickets recorded in `pos_voids_raw` / `receipt_voids`. |
| Flash Report | Daily operational snapshot matching raw register exports (`pos_s04_tickets`) to register reconciliations. |
| Register Reconciliation | End-of-day balancing record in `register_reconciliations` linking cash drawer counts to register sessions. |

## Metrics & Formulas

- **Store ZREL Net Sales** = Stored flash net revenue per store. Store s04 (`store_id = 4`) equals $777.76 (network total across stores 1–8 = $6,685.88; store 1 = $1,206.95, store 2 = $1,042.83, store 3 = $704.65, store 5 = $760.45, store 6 = $637.18, store 7 = $716.15, store 8 = $839.91).
- **Void Count** = `COUNT(*)` from `pos_voids_raw` or daily flash summaries; recorded as 0 across all flash entries for stores 1–8.
- **Store s04 Gross Ticket Total** = SUM(`total_amount`) from `pos_s04_tickets` reading 329 rows totaling $3,231.25 (average ticket $9.82).
- **Store s04 Item Gross Total** = SUM(`extended_price`) from `pos_s04_ticket_items` reading 768 rows totaling $3,321.50 (average item $4.32).
- **Store s04 Tendered Total** = SUM(`amount`) from `pos_s04_tenders` reading 310 rows totaling $3,414.25.

## Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `pos_s04_z_reports` | Completed end-of-day Z-report balancing records (8 rows). | Yes |
| `register_reconciliations` | Finalized terminal reconciliation session records (90 rows network-wide). | Yes |
| `receipt_voids` | Raw line and receipt void records (75 rows network-wide; 0 in daily flash). | No |
| `refunds` | Completed item returns (8 rows network-wide, gross amount $24.00). | No |

## Reporting Caveats

- Flash reporting lists 0 voids across all stores 1–8 despite 55 raw void rows in `pos_voids_raw` and 75 rows in `receipt_voids`.
- Store s04 has 8 `pos_s04_z_reports` spanning 2026-08-01 through 2026-08-04, while operational simulation runs through 2026-08-05 15:30:00.
- POS tender volume ($3,414.25 across 310 tenders) exceeds ticket gross sales ($3,231.25 across 329 tickets) due to tips and tax variances.