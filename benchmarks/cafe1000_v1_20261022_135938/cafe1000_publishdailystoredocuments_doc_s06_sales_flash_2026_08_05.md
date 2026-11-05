# Store s06 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from closed register Z-reports (`pos_z_reports`, `pos_s06_z_reports`). |
| Void Count | Total voided transaction/line items recorded during POS sessions (`receipt_voids`, `pos_voids_raw`). |
| Register Reconciliation | End-of-shift reconciliation balancing drawer cash and card tenders (`register_reconciliations`). |

## Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) from POS Z-report batch summaries; Store 6 flash targets $637.18 (network flash total across Stores 1–8 is $6,685.88).
- **Total Void Count** = COUNT(`receipt_voids.void_id`) per store flash window; Store 6 flash threshold is 0 voids.
- **Tender Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.total_amount`); evaluated against 313 tenders ($3,106.89) versus 327 tickets ($2,926.69).

## Status Encodings

| Stored Value | Meaning | Counts Toward Flash |
| --- | --- | --- |
| `ZREL` | Official register Z-report daily closing net revenue | Yes |
| `CLOSED` | Register session closed and reconciled across 90 `register_sessions` | Yes |
| `VOID` | Cancelled item/receipt in `receipt_voids` (75 system rows) | No |

## Reporting Caveats

- Store 6 daily flash records $637.18 ZREL net sales with 0 voids, despite the system tracking 55 total `pos_voids_raw` and 75 `receipt_voids` across network stores.
- Store 6 operational POS data spans 2026-08-01 through 2026-08-04 with 8 Z-reports (`pos_s06_z_reports`), 327 tickets, and 703 ticket items.
- Tender settlements in `pos_s06_tenders` ($3,106.89) exceed ticket gross revenue ($2,926.69) due to tips and tax allocations.
- Do not combine `franchise_daily_sales_reports` (48 rows covering franchise units F01–F12) with store s06 company POS tables.