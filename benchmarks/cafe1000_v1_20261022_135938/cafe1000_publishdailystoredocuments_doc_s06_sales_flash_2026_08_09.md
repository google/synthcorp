# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Recognized net sales from closed register sessions after promotions and discounts. |
| Void Count | Sum of cancelled ticket items or unfulfilled transactions logged in `receipt_voids`. |
| Sales Flash | Preliminary intra-day or end-of-day register snapshot published prior to GL journal lock. |

## Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) sourced from `view_daily_sales_flash_summary_2026_08_08`; store_id 6 is 993.43 (flash store total across stores 1–8 is 8,332.00).
- **Void Count** = SUM(`void_count`) from daily sales flash tables; threshold must equal 0 across all 8 reporting stores.
- **Tender Settled Volume** = SUM(`amount`) from `pos_s06_tenders` (volume: 619 records, gross amount: $6,360.94, average ticket: $10.28).
- **POS Ticket Total** = SUM(`gross_amount`) from `pos_s06_tickets` (volume: 644 records, gross amount: $6,022.16, average ticket: $9.35).

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Final released revenue batches from closed registers | Yes |
| `VOID` | Cancelled items recorded in POS logs | No |
| `REFUND` | Processed item return or reversal | No |

## Reporting Caveats

- Store 6 (`store_id = 6`) flash sales of 993.43 and 0 voids represent the single-day flash view, whereas table `pos_s06_tickets` tracks 644 tickets across the 2026-08-01 to 2026-08-08 operational window.
- All 8 reporting entities in the daily sales flash batch (stores 1 through 8) report a `void_count` of 0.
- Daily flash views (`view_daily_sales_flash_summary_2026_08_01` through `2026_08_09`) contain exactly 8 store rows per snapshot partition.
- Audit register reconciliations against `pos_s06_z_reports` (16 total rows); check `pos_sync_errors` (3 rows system-wide) if flash values diverge from POS item rolls.