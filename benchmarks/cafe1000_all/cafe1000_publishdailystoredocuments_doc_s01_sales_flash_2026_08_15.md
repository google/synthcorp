# Store s01 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report sales release reflecting net finalized register revenue. |
| Void Count | Count of aborted transactions or line cancellations prior to settlement. |
| Flash Summary | Daily store-level operational snapshot from `view_daily_sales_flash_summary_*`. |
| Register Reconciliation | Daily POS terminal balance audit logged in `register_reconciliations` (270 rows). |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from POS Z-reports post-discount, excluding taxes. Store 1 logs $1,673.49; total across all 8 flash stores is $8,601.63.
- **Void Count** = SUM(`void_count`) per store day. Set to 0 across all 8 stores in the daily flash feed; table `pos_voids_raw` holds 198 total historical voids.
- **Average Store Ticket** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`). Store 1 achieved $10.44 across 1,795 tickets ($18,738.74 gross in `pos_s01_tickets`).
- **Net Register Variance** = Stored in `int_cash_variances` (126 rows, -$15.00 total across 2026-08-08 to 2026-08-14).

## Status Encodings

| Stored Value | Meaning | Counts in Sales Flash |
| --- | --- | --- |
| `ZREL` | Finalized Z-report net sales release batch. | Yes |
| `COMPLETED` | Fully tendered transaction in `receipts` (11,385 rows). | Yes |
| `VOID` | Cancelled pre-tender line/ticket in `receipt_voids` (225 rows). | No |
| `REFUND` | Post-tender reversal in `refunds` (24 rows, $104.00). | No |

## Store Daily Flash Summary

| Store ID | ZREL Net Sales ($) | Void Count |
| --- | --- | --- |
| 1 | 1,673.49 | 0 |
| 2 | 1,556.20 | 0 |
| 3 | 893.78 | 0 |
| 4 | 900.88 | 0 |
| 5 | 863.72 | 0 |
| 6 | 1,089.51 | 0 |
| 7 | 464.78 | 0 |
| 8 | 1,159.27 | 0 |

## Reporting Caveats

- `pos_s01_z_reports` covers 42 batches spanning 2026-08-01 to 2026-08-14; intra-day sales on 2026-08-15 remain in active sessions (`register_sessions`) until EOD release.
- Daily flash views cover only store IDs 1 through 8, whereas the physical estate comprises 26 locations in `stores`.
- Raw discounts (`pos_discounts_raw`: 5,753 records, $3,343.45) are subtracted before computing `zrel_net_sales`.
- Voids prior to payment do not increment tender tables; post-settlement returns post exclusively to `refunds` and do not alter `void_count`.