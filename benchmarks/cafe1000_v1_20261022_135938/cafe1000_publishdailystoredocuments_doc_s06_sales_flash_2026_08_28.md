# Store s06 Daily Sales Flash Reference

Operational revenue flash and register audit reference covering corporate store locations (`store_id` 1 through 8), including Store s06 (`store_id = 6`).

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Daily summary reporting flash revenue and operational register activity per store. |
| ZREL Net Sales | Net sales extracted from daily Z-reports (`pos_z_reports` / `pos_s06_z_reports`) net of discounts. |
| Void Count | Total count of voided line items or transactions recorded in register logs (`void_count` / `pos_voids_raw`). |
| Register Reconciliation | Daily register settlement matching drawer counts to system tender totals (`register_reconciliations`). |

## Bespoke Metric Formulas & Targets

- **Store s06 ZREL Net Sales**: Target metric reading $1,202.31 for `store_id = 6`, derived from POS Z-report daily totals.
- **Store Void Rate**: Evaluated as `void_count` ÷ total tickets; baseline flash expects `void_count = 0` across all corporate stores.
- **Corporate Network Flash Total**: Sum of `zrel_net_sales` across stores 1–8: `SUM(zrel_net_sales)` = $10,178.32 (Store 1: $1,523.91, Store 2: $1,685.49, Store 3: $1,216.78, Store 4: $1,050.70, Store 5: $1,210.57, Store 6: $1,202.31, Store 7: $1,137.72, Store 8: $1,150.93).
- **Register Drawer Variance**: `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; tracked across 504 reconciliation sessions.

## Flash Summary & Status Encodings

| Stored Store ID | ZREL Net Sales ($) | Void Count | Counts in Network Flash |
| --- | --- | --- | --- |
| `1` | 1523.91 | 0 | Yes |
| `2` | 1685.49 | 0 | Yes |
| `3` | 1216.78 | 0 | Yes |
| `4` | 1050.70 | 0 | Yes |
| `5` | 1210.57 | 0 | Yes |
| `6` | 1202.31 | 0 | Yes |
| `7` | 1137.72 | 0 | Yes |
| `8` | 1150.93 | 0 | Yes |

## Reporting Caveats

- `pos_s06_tickets` contains 2,240 tickets ($26,491.22 gross) and 54 Z-reports; flash summaries aggregate by date slice rather than lifetime POS volume.
- Refund records (48 across chain, $352.00) are processed outside raw ticket voids and do not increment `void_count`.
- Reconciliations span 24 active registers across 510 register sessions from 2026-08-01 through 2026-08-28.
- Online orders (6,108 orders, $52,281.50) bypass physical drawer counts and register reconciliations.