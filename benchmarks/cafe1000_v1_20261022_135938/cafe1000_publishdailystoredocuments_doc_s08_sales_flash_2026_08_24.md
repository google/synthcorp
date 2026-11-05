# Store s08 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net realized sales post-discount and line exclusions reported in the daily flash feed. |
| Void Count | Sum of invalidated transactions sourced from `pos_voids_raw` and `receipt_voids`. |
| Z-Report | Final end-of-day register reconciliation record stored in `pos_z_reports`. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = `SUM(ticket_items.amount) - SUM(discounts.amount)` for release-eligible tickets; Store 8 flash records 975.33.
- **Total Void Count** = `COUNT(void_id)` from `receipt_voids` / `pos_voids_raw`; threshold is 0 tolerance before audit flagging (all 8 flash stores report 0).
- **Z-Report Tender Variance** = `SUM(pos_s08_tenders.amount) - SUM(pos_s08_z_reports.total_amount)`; evaluated per register batch.

## Status Encodings

| Stored Value | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `ZREL` | Finalized revenue transaction released for flash reporting | Yes |
| `VOID` | Revoked or cancelled ticket item | No |

## Reporting Caveats

- Store 8 (`store_id = 8`) generated 975.33 in ZREL net sales with 0 voids; network store flash totals 9,263.43 across stores 1 through 8 (store 1: 1514.03, store 2: 1568.35, store 3: 1018.81, store 4: 881.29, store 5: 1014.66, store 6: 1123.05, store 7: 1167.92).
- Full partition history in `pos_s08_tickets` spans 2,061 rows ($22,948.59 gross), 5,225 rows in `pos_s08_ticket_items` ($23,638.30), and 46 `pos_s08_z_reports`.
- Tender aggregates from `pos_s08_tenders` total 1,989 rows ($24,440.75 gross) and exceed net sales due to tips and tax lines.
- Store operational window covers 2026-08-01 through 2026-08-23; simulation state is current as of 2026-08-24 15:30:00.