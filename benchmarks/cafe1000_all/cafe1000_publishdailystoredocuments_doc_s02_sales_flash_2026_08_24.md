# Store s02 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales finalized upon register batch closing and Z-report release. |
| Void Count | Cumulative quantity of cancelled receipts or line voids prior to tender settlement. |
| Daily Flash | Preliminary intraday revenue summary across operating stores (stores 1 through 8). |
| Drawer Reconciliation | Comparison of recorded register count against terminal tenders (`bb_tbl_drawer_count`). |

## 2. Bespoke Metric Formulas and Thresholds

- **Store 2 Flash Net Sales**: Read directly as `zrel_net_sales` = 1568.35.
- **Store 2 Void Count**: Read directly as `void_count` = 0 (all 8 stores report 0 in the flash batch).
- **Cash Variance**: Calculated as `cash_drawer_counts.actual_amount` − `expected_amount`. Tolerance threshold is 0.00; historical aggregate variance across `int_cash_variances` is -$37.00 over 288 rows.

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `ZREL` | Z-Report Released; net revenue finalized in flash reporting. | Yes |
| `ACTIVE` | Open register session; unfinalized intraday sales. | No |
| `VOID` | Transaction aborted prior to drawer settlement. | No |

## 4. Reporting Caveats

- Store 2 flash figures reflect 1568.35 in net sales with 0 voids, while historical store table `pos_s02_tickets` contains 2,953 records ($33,186.34) across 69 Z-reports.
- Cumulative tenders in `pos_s02_tenders` total 2,848 rows ($35,205.12), differing from ticket line items (`pos_s02_ticket_items`: 7,547 rows, $34,268.85) due to tips and payment fees.
- All 8 active stores in the reporting extract contain a `void_count` of 0, despite system-wide totals logging 358 `receipt_voids` and 321 `pos_voids_raw`.
- Flash reporting excludes sales tax remittances and unredeemed gift card balances.