# Store s02 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue released from finalized POS terminal Z-reports after deducting promotions and sales tax. |
| Daily Sales Flash | Fast-close operational sales summary aggregated per store day across active registers. |
| Void Count | Total count of cancelled lines or aborted transactions logged in POS void records. |
| Register Reconciliation | End-of-day drawer balancing balancing physical drawer count against expected terminal tenders. |

## Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) from `pos_z_reports` filtered by store; store 2 flash baseline is $1,472.42.
- **Total Void Count** = COUNT(`void_id`) from `pos_voids_raw` or `receipt_voids`; flash threshold is 0.
- **Tender Variance** = SUM(`actual_amount`) − SUM(`expected_amount`) from `register_reconciliations`; must equal $0.00 to pass reconciliation without review.

## Status Encodings

| Stored Value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Terminal Z-report finalized and released to daily sales reporting | Yes |
| `VOID` | Cancelled line or aborted ticket in `receipt_voids` | No |
| `OPEN` | Active register session in `register_sessions` pending close | No |

## Reporting Caveats

- Store s02 (`store_id: 2`) achieved the highest daily flash revenue ($1,472.42, 0 voids) among the 8 reporting stores, where peer sales ranged from $854.52 (`store_id: 4`) to $1,336.04 (`store_id: 1`).
- All 8 active stores reported exactly 0 voids in the daily sales flash summary dataset.
- POS data for store s02 contains 1,635 tickets ($16,443.08) and 39 Z-reports across the operational window 2026-08-01 through 2026-08-13.
- Register reconciliations across the 18 terminal registers encompass 252 sessions; flash sales exclude pending online order adjustments.