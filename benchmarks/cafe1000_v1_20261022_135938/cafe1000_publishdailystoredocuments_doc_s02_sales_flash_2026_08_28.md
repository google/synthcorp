# Store s02 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report release metric representing finalized register net sales. |
| Sales Flash | Daily provisional revenue summary reported across active store registers. |
| Void Count | Count of voided transactions recorded prior to end-of-day register closing. |

## Metrics and Thresholds

- **ZREL Net Sales** = SUM(`pos_s02_tickets.total_amount`) validated against `pos_s02_z_reports`; Store 2 yields 1685.49 (peer range: Store 4 at 1050.70 to Store 2 at 1685.49).
- **Store Void Count** = COUNT(`receipt_voids.receipt_id`) per store session; evaluates to 0 across all 8 reporting stores.
- **Flash Reconciliation Threshold** = ABS(SUM(`pos_s02_tenders.amount`) - SUM(`pos_s02_tickets.total_amount`)); must evaluate to 0.00 for balanced register closure.

## Status Encodings

| Stored Value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Released net sales from approved Z-report | Yes |
| `VOID` | Cancelled POS ticket logged in `pos_voids_raw` | No |
| `RECON` | Balanced register session in `register_reconciliations` | Yes |

## Reporting Caveats

- Daily flash metrics cover stores 1 through 8 with zero voids logged (Store 1: 1523.91, Store 2: 1685.49, Store 3: 1216.78, Store 4: 1050.70, Store 5: 1210.57, Store 6: 1202.31, Store 7: 1137.72, Store 8: 1150.93).
- Store 2 operational volume comprises 3,462 tickets ($40,246.48 gross), 9,118 items, and 81 Z-reports spanning 2026-08-01 through 2026-08-27.
- Simulation timestamp is 2026-08-28 15:30:00; unclosed register sessions post to the subsequent flash date.
- Cumulative `pos_s02_tenders` count 3,345 records ($42,735.91) and must be filtered by business date rather than batch file date.