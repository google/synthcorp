# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net recognized revenue reported on register Z-reports (`pos_z_reports`, `pos_tickets_raw`). |
| Void Count | Total line or ticket voids logged during register shifts (`pos_voids_raw`, `receipt_voids`). |
| Flash Report | Daily provisional sales roll-up generated across active retail stores (s01–s08). |
| Reconciliation | Drawer balancing of tender tallies against cash counts in `register_reconciliations`. |

## Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) FROM `pos_z_reports` WHERE `status = 'ZREL'`; Store 6 baseline flash value is 997.60.
- **Void Count** = COUNT(`void_id`) FROM `receipt_voids` per store operational date; baseline threshold is 0.
- **Drawer Variance** = SUM(`actual_cash`) − SUM(`expected_cash`) FROM `cash_drawer_counts`; operational target is $0.00.

## Status Encodings

| Stored value | Meaning | Counts toward sales flash |
| --- | --- | --- |
| `ZREL` | Released register Z-report revenue summary | Yes |
| `COMP` | Completed customer transaction | Yes |
| `VOID` | Cancelled item or ticket prior to tender finalization | No |
| `OPEN` | Active unclosed register session | No |

## Daily Flash Baseline Summary

| Store ID | Store Code | ZREL Net Sales ($) | Void Count |
| --- | --- | --- | --- |
| 1 | Store s01 | 1342.35 | 0 |
| 2 | Store s02 | 1256.91 | 0 |
| 3 | Store s03 | 913.71 | 0 |
| 4 | Store s04 | 1046.34 | 0 |
| 5 | Store s05 | 1073.57 | 0 |
| 6 | Store s06 | 997.60 | 0 |
| 7 | Store s07 | 1119.40 | 0 |
| 8 | Store s08 | 1061.94 | 0 |

## Reporting Caveats

- Store s06 operations encompass 1,256 tickets, 3,038 ticket items, 1,213 tenders, and 30 Z-reports (2026-08-01 through 2026-08-15).
- Void count is zero across all 8 flash stores despite 213 records in `pos_voids_raw` across other sessions.
- Flash sales exclude refunds (32 total company-wide transactions totaling $168.00).
- Flash figures represent provisional terminal captures prior to reconciliation against bank statement lines (94 total lines).