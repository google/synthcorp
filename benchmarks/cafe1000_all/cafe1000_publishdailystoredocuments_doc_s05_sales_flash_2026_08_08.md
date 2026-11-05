# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales revenue derived from register Z-reports and reconciled tickets excluding sales tax and voids. |
| Sales Flash | Rapid intraday snapshot compiled across stores 1 through 8 from POS feeds. |
| Void Count | Sum of cancelled ticket lines and pre-settlement voids logged in the operational window. |
| Register Reconciliation | Cash drawer balancing record pairing register sessions to closing POS tallies. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`pos_tickets.net_total`) − SUM(`pos_discounts.amount`) for settled tickets where status = `ZREL`; reads `net_total` from `pos_s05_tickets` and discount subtractions from `pos_discounts_raw`.
- **Intraday Void Count** = COUNT(`void_id`) from `receipt_voids` linked to current-day register sessions; threshold alert triggers if `void_count` > 5 per shift.
- **Drawer Variance** = `closing_cash` − `opening_cash` − `tender_cash_total`; reads `cash_drawer_counts` and `register_reconciliations`.

## Status Code Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `ZREL` | Reconciled POS sales eligible for net revenue reporting. | Yes |
| `VOID` | Cancelled line or aborted ticket before tender completion. | No |
| `REFUND` | Settled transaction reversed post-close. | No |
| `OPEN` | Active register session without completed Z-report. | No |

## Daily Flash Values (2026-08-08)

| Store ID | Store Code | ZREL Net Sales ($) | Void Count |
| --- | --- | --- | --- |
| 1 | s01 | 1610.35 | 0 |
| 2 | s02 | 1494.05 | 0 |
| 3 | s03 | 957.06 | 0 |
| 4 | s04 | 970.54 | 0 |
| 5 | s05 | 898.98 | 0 |
| 6 | s06 | 1026.01 | 0 |
| 7 | s07 | 1038.88 | 0 |
| 8 | s08 | 1108.94 | 0 |

## Reporting Caveats

- As of simulation timestamp 2026-08-08 15:30:00, all 8 stores show `void_count = 0` in `view_daily_sales_flash_summary_2026_08_08`.
- Historical `pos_s05_tickets` has 598 rows ($5,464.88 gross) and 14 `pos_s05_z_reports` covering 2026-08-01 through 2026-08-07; daily flash reflects the active cycle only.
- Unclosed register sessions from the 144 global `register_sessions` do not finalize to `register_reconciliations` until end-of-day drawer close.
- 122 global `receipt_voids` exist in the raw partition, but none intersect the 2026-08-08 flash batch.