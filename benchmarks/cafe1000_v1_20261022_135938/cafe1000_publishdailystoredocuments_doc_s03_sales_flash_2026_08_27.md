# Store s03 Daily Sales Flash & Revenue Reconciliation

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales revenue derived from closed register Z-reports in `pos_z_reports` and daily summary views. |
| Void Count | Total quantity of cancelled line items or transactions recorded in register sessions. |
| Daily Sales Flash | Preliminary day-close snapshot across all active operational stores (`store_id` 1 to 8). |
| Register Reconciliation | Daily settlement matching tenders from `pos_s03_tenders` to cash drawers and card processors. |

## 2. Metric Formulas

- **ZREL Net Sales** = SUM(`net_amount`) WHERE status = `ZREL` across closed register sessions. Store s03 (`store_id` = 3) reports 1272.29.
- **Store Flash Void Count** = COUNT(`void_id`) from register void logs. Store s03 reports 0 voids.
- **Network Flash Total** = SUM(`zrel_net_sales`) across reporting units. Total is 10276.75 across stores 1 through 8 (1: 1501.42, 2: 1950.34, 3: 1272.29, 4: 1083.5, 5: 1071.85, 6: 1037.41, 7: 1282.91, 8: 1077.03).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Sales Flash |
| --- | --- | --- |
| `ZREL` | Z-report released and reconciled for financial flash posting | Yes |
| `ACTIVE_L2` | Active register session pending end-of-day settlement | No |

## 4. Reporting Caveats

- Store s03 cumulative operational volume contains 2,114 tickets ($24,639.28 gross revenue), 5,592 ticket items, and 52 Z-reports from 2026-08-01 to 2026-08-26.
- Flash summaries (`view_daily_sales_flash_summary_2026_08_27`) report exactly 8 store rows with 0 voids across all units.
- Cumulative tender gross in `pos_s03_tenders` is $26,138.70 across 2,037 transactions; differences from ticket gross ($24,639.28) stem from line modifiers ($25,372.45 item total) and sales tax.
- Registers open past midnight without a completed Z-report remain `ACTIVE_L2` and are excluded from the current flash run.