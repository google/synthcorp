# Store s07 Daily Sales Flash Reference

Operational date 2026-08-01: 793 receipts ($7,389.32 gross revenue), 1,794 receipt lines ($7,616.75), 18 register sessions, and 18 register reconciliations across active stores.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales recognized from completed register sessions posted under status `ZREL`. |
| Void Count | Total count of voided line items or transactions recorded in `receipt_voids` (16 total platform voids). |
| Flash Summary | Daily store-level aggregated revenue from `view_daily_sales_flash_summary_2026_08_01` (8 store rows). |
| Register Reconciliation | End-of-day register balancing entry stored in `register_reconciliations` (18 rows). |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`receipts.total_amount`) for session reconciliation status `ZREL`. Store s07 reported exactly $820.30.
- **Store Flash Void Count** = COUNT(`receipt_voids.id`) attributed to the store session; all 8 reporting stores flash 0 voids in the daily flash view.
- **Platform Average Receipt Ticket** = SUM(`receipts.total_amount`) ÷ COUNT(`receipts.id`), averaging $9.32 across 793 records.
- **Modifier Contribution** = SUM(`receipt_line_modifiers.amount`), totaling $1,065.90 across 1,338 modifier lines.

## Store Flash Reporting (2026-08-01)

| Store ID | Stored Status | ZREL Net Sales | Void Count | Counts in Flash |
| --- | --- | --- | --- | --- |
| `1` | `ZREL` | $1,357.58 | 0 | Yes |
| `2` | `ZREL` | $1,030.94 | 0 | Yes |
| `3` | `ZREL` | $847.34 | 0 | Yes |
| `4` | `ZREL` | $890.80 | 0 | Yes |
| `5` | `ZREL` | $846.95 | 0 | Yes |
| `6` | `ZREL` | $672.99 | 0 | Yes |
| `7` (s07) | `ZREL` | $820.30 | 0 | Yes |
| `8` | `ZREL` | $772.03 | 0 | Yes |

## Reporting Caveats

- `refunds` contains 0 rows; customer refund adjustments are tracked via 14 `refund_requests` ($202.00) and 14 `goodwill_credits` ($167.50).
- Platform-wide `receipt_voids` has 16 records, but daily flash aggregations filter strictly to active operational register batches, displaying 0 voids.
- Store s07 net sales ($820.30) reconcile against 18 platform register reconciliations and sessions dated 2026-08-01.