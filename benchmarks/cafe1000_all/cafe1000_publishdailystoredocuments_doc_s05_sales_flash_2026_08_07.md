# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue released from finalized POS register reconciliation Z-reports. |
| Daily Sales Flash | Rapid intraday snapshot derived from register sessions prior to general ledger close. |
| Total Void Count | Count of voided transaction and line reversal entries recorded during a register session. |

## Metrics

- **ZREL Net Sales** = SUM(`net_amount`) from register reconciliation reports; for store 5 this is $729.47 (peer stores: store 1 $1,197.95, store 2 $1,242.65, store 3 $721.79, store 4 $817.99, store 6 $753.02, store 7 $699.58, store 8 $1,085.01).
- **Total Void Count** = COUNT(`receipt_voids.void_id`) per store session; evaluates to 0 across all 8 reporting stores in the flash extract.
- **Register Variance** = ABS(`cash_drawer_counts.closing_amount` − `register_reconciliations.expected_amount`); variance exceeding $5.00 triggers manager sign-off.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Reconciled register Z-report released | Yes |
| `VOID` | Transaction or line item voided | No |
| `REFUND` | Settled line refunded post-tender | No |

## Reporting Caveats

- Store 5 cumulative POS activity spans 514 tickets ($4,711.37) and 12 Z-reports; flash figures isolate single-day reconciliations.
- Flash `void_count` is 0 across all 8 stores despite 85 rows in `pos_voids_raw` and 106 rows in `receipt_voids` across the full simulation window.
- POS tenders for store 5 sum to $5,010.89 across 497 rows; tender amounts include tips and taxes and must not be compared directly against ZREL net sales.
- Franchise daily tables (`fr_f01_daily_sales` through `fr_f12_daily_sales`, 6 rows each) apply only to franchise units and exclude corporate stores s01 through s08.