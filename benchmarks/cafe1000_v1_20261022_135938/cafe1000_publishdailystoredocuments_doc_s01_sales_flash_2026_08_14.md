# Store s01 Daily Sales Flash & Revenue Reconciliation

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Recognized net sales revenue reported via Z-reports (`pos_z_reports` / `pos_s01_z_reports`). |
| Void Count | Total count of voided line transactions recorded on registers (`receipt_voids` / `pos_voids_raw`). |
| Daily Sales Flash | Daily provisional roll-up of net revenue and register session counts across store locations. |
| Register Reconciliation | End-of-day verification matching tender totals against register session cash drawer counts. |

## 2. Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales**: SUM(`net_sales`) from `pos_z_reports` per store; Store 1 benchmark is $1,336.04.
- **Store Flash Total Net Sales**: SUM(`zrel_net_sales`) across stores 1 through 8 equals $8,646.90.
- **Void Count**: COUNT(`void_id`) from `receipt_voids` / `pos_voids_raw`; flash report baseline void count is 0 for all reporting stores (stores 1–8).
- **Cash Variance**: Calculated as `counted_amount` − `expected_amount` from `int_cash_variances` (108 records, total $-16.00, average $-0.15).

## 3. Store Daily Sales Flash (Baseline)

| Store ID | Stored ZREL Net Sales | Stored Void Count | Counts Toward Flash |
| --- | --- | --- | --- |
| `1` | $1,336.04 | 0 | Yes |
| `2` | $1,472.42 | 0 | Yes |
| `3` | $861.34 | 0 | Yes |
| `4` | $854.52 | 0 | Yes |
| `5` | $1,115.07 | 0 | Yes |
| `6` | $905.41 | 0 | Yes |
| `7` | $1,065.33 | 0 | Yes |
| `8` | $1,021.18 | 0 | Yes |

## 4. Reporting Caveats

- `pos_s01_tickets` contains 1,682 records ($17,376.10 gross), but flash reconciliation reads `pos_s01_z_reports` (39 rows) for official ZREL net sales.
- Refund records (`refunds`: 24 rows, $104.00) are handled separately from register voids (`receipt_voids`: 210 rows; `pos_voids_raw`: 183 rows).
- Total register sessions and reconciliations count 252 rows each; unmatched sessions do not post into daily flash summary views.