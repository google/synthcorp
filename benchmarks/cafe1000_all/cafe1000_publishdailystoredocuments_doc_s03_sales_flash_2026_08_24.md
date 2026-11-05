# Store s03 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register-closed net sales reported on the daily sales flash view prior to general ledger posting. |
| Void Count | Sum of cancelled pre-tender transactions from `receipt_voids` and `pos_voids_raw`. |
| Z-Report | Terminal end-of-day register balancing report logged in `pos_s03_z_reports`. |
| Flash Reconciliation | Verification check matching `pos_s03_tenders` to balanced drawer sessions. |

## Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) from POS ticket items minus item discounts; Store s03 daily flash baseline is exactly 1018.81.
- **Void Count** = COUNT(`void_id`) from `receipt_voids`; Store s03 reports `void_count = 0` for the flash period.
- **Z-Report Tender Variance** = ABS(SUM(`pos_s03_tenders.amount`) − SUM(`pos_s03_z_reports.gross_amount`)); must equal 0.00 across all 46 Z-reports.

## Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Released net sales from POS register flash aggregation. | Yes |
| `VOID` | Voided transaction or line cancellation (0 recorded for s03 flash). | No |
| `BALANCED` | Register drawer reconciliation matched with zero cash/tender discrepancy. | Yes |

## Reporting Caveats

- Store s03 reported $1,018.81 in `zrel_net_sales` with 0 voids; network cohort values are Store 1 ($1,514.03), Store 2 ($1,568.35), Store 4 ($881.29), Store 5 ($1,014.66), Store 6 ($1,123.05), Store 7 ($1,167.92), and Store 8 ($975.33).
- Operational window for `pos_s03_z_reports` spans 2026-08-01 through 2026-08-23 across 46 closed reports.
- Store s03 cumulative volume consists of 1,887 tickets ($21,362.44), 4,858 ticket items ($21,972.55), and 1,816 tenders ($22,631.20).
- Daily flash values originate from `view_daily_sales_flash_summary_YYYY_MM_DD` tables (8 store rows per day) and exclude pending unclosed drawers.