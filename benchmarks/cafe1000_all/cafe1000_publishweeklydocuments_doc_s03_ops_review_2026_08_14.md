# Store s03 Operations Review - Week Ending 2026-08-14 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Throughput | Completed customer orders tallied by `receipt_count` over operational operating days. |
| Sales Variance | Difference between current period and prior period `net_sales`. |
| Z-Report Reconciliation | End-of-day register closure record in `pos_s03_z_reports` auditing tenders against receipts. |
| Grinder Calibration | Measured espresso grind dispersion recorded in `grinder_calibrations` (target range 16.0–38.0). |

## 2. Bespoke Metric Formulas and Thresholds

- **Weekly Sales Growth** = (`net_sales` [current week] − `net_sales` [prior week]) ÷ `net_sales` [prior week]; week ending 2026-08-14 generated $60,665.80 vs $47,685.81 prior week (+27.22%).
- **Average Receipt Value** = `net_sales` ÷ `receipt_count`; week ending 2026-08-14 averaged $11.84 across 5,124 receipts vs $9.28 across 5,137 receipts prior week.
- **Tax Collection Ratio** = `tax_collected` ÷ `net_sales`; reads `tax_collected` ($5,157.82 on 2026-08-14 vs $4,056.15 on 2026-08-07), target exactly 8.50%.
- **POS Capture Variance** = (`pos_s03_tickets` volume − unified receipts count); raw store terminal recorded 1,056 tickets totaling $10,969.19 across 26 Z-reports.

## 3. Status and Category Encodings

| Stored Value | Meaning | Counts in Operations |
| --- | --- | --- |
| `ACTIVE` | Store s03 operational location under America/Los_Angeles timezone | Yes |
| `COMPLETED` | Fully tendered transactions in `pos_s03_tenders` (1,015 records, $11,646.62) | Yes |
| `ZREL` | Loyalty earn scan validated without settlement failure | Yes |
| `VOID` | Cancelled order lines in `int_voids_and_comps` ($0.00 store value) | No |

## 4. Reporting Caveats

- Week ending 2026-08-14 cut off at simulation time 17:00:00; final hour throughput (17:00:00–18:00:00) is pending batch sync.
- Raw store table `pos_s03_z_reports` contains 26 rows ending 2026-08-13; final 2026-08-14 Z-reports reconcile on overnight cron.
- Equipment calibrations in `grinder_calibrations` report between 16.0 and 38.0; any reading outside bounds requires unscheduled maintenance.
- Store replenishment and inventory variances for s03 are locked to weekly snapshots dated 2026-08-07 and 2026-08-14.