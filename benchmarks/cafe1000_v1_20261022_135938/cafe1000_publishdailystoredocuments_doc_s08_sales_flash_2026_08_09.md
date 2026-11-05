# Store s08 Daily Sales Flash Reference

Operational revenue flash reporting for Store 8 (`store_id = 8`) and peer units across the 2026-08-01 through 2026-08-08 reporting cycle.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | POS transaction status representing cleared, ledger-released net sales after discounts. |
| Daily Sales Flash | Preliminary next-day revenue snapshot extracted before final register reconciliation. |
| Void Count | Total invalidated items or aborted receipts logged in `pos_voids_raw` or `receipt_voids`. |
| Z-Report | Final end-of-day register closing batch record stored in `pos_s08_z_reports`. |

## Metrics and Formulas

- **ZREL Net Sales** = SUM(`net_amount`) WHERE `status = 'ZREL'`. Store 8 posted $884.14 in the flash cycle; peer stores 1 through 7 posted $1,503.43, $1,383.44, $895.77, $1,001.98, $864.76, $993.43, and $805.05 respectively ($8,332.00 total across all 8 stores).
- **Total Void Count** = COUNT(`void_id`) from `receipt_voids`; recorded as 0 across all 8 reporting stores in this flash dataset.
- **Register Tender Reconciliation** = SUM(`pos_s08_tenders.gross_revenue`) − SUM(`pos_s08_z_reports.gross_revenue`). Total Store 8 tender volume across all 16 Z-reports is $7,243.80 across 699 tenders against 722 tickets ($6,796.89 ticket gross).

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Fully tendered and released transaction | Yes |
| `VOID` | Cancelled transaction line item (`pos_voids_raw`) | No |
| `REFUND` | Post-tender reversal (`refunds`) | No |

## Reporting Caveats

- Flash figures reflect unadjusted counter sales and omit external channel adjustments (`dd_adjustments` and `ue_disputes`).
- Store 8 carries 16 rows in `pos_s08_z_reports`; multi-register sessions must be summed per business date to match daily flash aggregates.
- Total void count of 0 reflects register-level completed tickets; voided lines logged prior to tender completion do not increment this counter.
- Flash reporting covers corporate stores 1–8; franchise daily sales reports (`fr_f01`–`fr_f12`) report separately through `franchise_daily_sales_reports`.