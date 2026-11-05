# Store s01 Daily Sales Flash Reference

Operational flash metrics and reconciliation baselines across 8 corporate stores through simulation timestamp 2026-08-09 15:30:00.

## Terminology

| Term | Definition |
| --- | --- |
| Flash Sales | Preliminary daily gross sales extracted before end-of-day register balancing. |
| ZREL Net Sales | Net realized register sales finalized from POS Z-reports (`pos_z_reports` / `pos_s01_z_reports`). |
| Void Count | Total count of voided line or ticket events recorded prior to drawer close (`receipt_voids`, `pos_voids_raw`). |
| Over/Short | Drawer reconciliation variance (`int_cash_variances`) between expected cash tender and physical count. |

## Bespoke Metric Formulas & Thresholds

- **Store Flash Net Sales**: SUM(`gross_amount` - `discount_amount`) from `pos_tickets_raw` filtered by `status = 'ZREL'`. Store 1 baseline is $1,503.43 (vs. system total across 8 stores of $8,331.98).
- **Store Flash Void Count**: COUNT(`void_id`) from `receipt_voids` for the reporting day. Base flash state records 0 voids across all 8 reporting stores.
- **Cash Drawer Variance**: SUM(`actual_cash` - `expected_cash`) from `cash_drawer_counts`. Total variance across 18 audited register events equals -$1.00.
- **Franchise Daily Sales Allocation**: SUM(`reported_sales`) from `franchise_daily_sales_reports` totaling $5,536.00 across 96 store-day records (mean $57.67).

## Status Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `ZREL` | Finalized POS register transaction cleared via Z-report | Yes |
| `COMP` | Completed normal sales receipt in `receipts` ($66,583.33 gross across 6,854 rows) | Yes |
| `VOID` | Cancelled line or aborted ticket in POS stage (`receipt_voids` = 136 rows) | No |
| `REF` | Customer refund event posted in `refunds` (16 rows totaling $72.00) | No |

## Reporting Caveats

- Store 1 daily baseline ($1,503.43 net sales, 0 voids) reflects preliminary flash state; full historical POS archive contains 1,069 tickets and 24 Z-reports for store s01.
- Online orders through delivery aggregators (`fct_online_orders`, 224 rows on 2026-08-08) clear outside POS drawer totals and must not be mixed into register tender reconciliations.
- Third-party DoorDash and UberEats adjustments ($-40.40 and $-42.60 across 29 disputes each) reconcile via weekly settlement tables, not daily store cash reports.