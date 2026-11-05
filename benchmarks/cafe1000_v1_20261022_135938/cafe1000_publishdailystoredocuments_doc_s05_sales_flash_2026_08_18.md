# Store s05 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted directly from register Z-reports after deductions and price adjustments. |
| Daily Sales Flash | Preliminary intraday/end-of-day sales extract compiled prior to night GL reconciliation. |
| Void Count | Quantity of line or ticket voids initiated before payment completion. |
| Register Reconciliation | Daily balancing of counted drawer tender against POS closed register sessions in `register_reconciliations`. |

## 2. Metric Formulas and Thresholds

- **ZREL Net Sales** = `SUM(zrel_net_sales)` from POS terminal Z-reports; Store 5 records $1,136.66 in the daily flash.
- **Total Void Count** = `COUNT(void_id)` from terminal void logs; Store 5 recorded 0 voids.
- **Cohort Net Sales Benchmark** = Flash totals across stores 1–8: Store 1 ($1,342.92, 0 voids), Store 2 ($1,707.57, 0 voids), Store 3 ($965.74, 0 voids), Store 4 ($876.53, 0 voids), Store 5 ($1,136.66, 0 voids), Store 6 ($1,173.29, 0 voids), Store 7 ($825.50, 0 voids), Store 8 ($1,059.35, 0 voids).
- **POS Average Ticket** = `SUM(ticket_total) / COUNT(ticket_id)` in `pos_s05_tickets`; totals $15,054.51 across 1,422 tickets ($10.59 ticket average).
- **Drawer Discrepancy Threshold** = Cash drawer counts where `ABS(counted - expected) > 5.00` require manual reconciliation before closing register sessions.

## 3. Status Encodings

| Stored value | Meaning | Counts toward ZREL Net Sales |
| --- | --- | --- |
| `ZREL` | Valid register Z-report gross-to-net balance record | Yes |
| `CLOSED` | Register session balanced and closed in `register_sessions` | Yes |
| `VOID` | Item or order aborted before tender completion | No |
| `REFUND` | Settled transaction reversed via `refunds` post-sale | No |

## 4. Reporting Caveats

- `pos_s05_z_reports` contains 34 reports covering the operational range 2026-08-01 through 2026-08-17.
- Flash figures represent preliminary register telemetry; finalized accounting entries post nightly into `qbo_journal_entry`.
- All 8 flash cohort reporting locations registered a `void_count` of 0 during this reporting period.
- Post-tender customer adjustments are captured in `refunds` (32 company-wide records totaling $168.00) and do not increment `void_count`.