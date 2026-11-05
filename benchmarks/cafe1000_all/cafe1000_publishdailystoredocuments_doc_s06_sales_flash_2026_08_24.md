# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Recognized revenue event code for net daily sales flash reporting. |
| Sales Flash | Daily summary reporting store-level net sales and void counts. |
| POS Void | Pre-settlement cancellation recorded in register transaction logs. |
| Z-Report | End-of-day register balancing report stored in `pos_s06_z_reports`. |

## Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) grouped by `store_id`; Store s06 (`store_id = 6`) yields $1,123.05.
- **Void Count** = COUNT(`void_count`) per `store_id`; Store s06 yields 0.
- **Network Daily Flash Net Sales** = SUM(`zrel_net_sales`) across all 8 reporting stores; yields $9,263.44.
- **Store Reconciliation Delta** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.amount`); compares gross settled tender ($23,624.89) against gross ticket total ($22,151.05).

## Status Encodings

| Stored Value | Meaning | Counts in Flash Net Sales |
| --- | --- | --- |
| `ZREL` | Recognized net revenue line | Yes |
| `VOID` | Cancelled line or ticket before settlement | No |
| `REFUND` | Post-tender reversal in `refunds` table | No |

## Reporting Caveats

- Store s06 daily flash reports $1,123.05 in `zrel_net_sales` and 0 voids; the 8-store flash cohort ranges from $881.29 (store 4) to $1,568.35 (store 2) with 0 voids each.
- Store s06 operational totals cover 1,934 tickets ($22,151.05 gross), 5,024 ticket items ($22,813.85 gross), and 1,871 tenders ($23,624.89 gross) across 46 Z-reports (2026-08-01 to 2026-08-23).
- System-wide `receipt_voids` contains 358 records, but daily flash aggregation isolates POS-level daily voids.
- Do not mix company POS s06 extracts with franchise tables (`franchise_daily_sales_reports` contains 276 rows totaling $16,060.00).