# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales extracted from daily register Z-reports for reconciled business day sessions. |
| Void Count | Total voided line items or ticket cancellations logged in POS void records. |
| Flash Reconciliation | Audit cross-check matching Z-report flash totals against raw tickets and tender settlements. |

## Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`net_sales`) from `pos_z_reports`; Store 5 flash target is verbatim $863.72.
- **Total Void Count** = COUNT(`void_id`) from `pos_voids_raw` / `receipt_voids`; Store 5 flash target is 0.
- **Average Ticket Amount** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets` ($12,283.82 ÷ 1,167 = $10.53).
- **Tender Variance Threshold** = SUM(`amount`) from `pos_s05_tenders` ($12,954.38 across 1,125 rows) minus POS ticket revenue ($12,283.82 across 1,167 rows); investigate if delta exceeds daily cash drawer allowance.

## Status Encodings

| Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `ZREL` | POS Z-report released and locked for the register day. | Yes |
| `VOID` | Cancelled line or ticket recorded in `pos_voids_raw` (198 rows fleet-wide). | No |
| `REFUND` | Settled transaction reversal logged in `refunds` (24 rows fleet-wide, $104.00 gross). | No |

## Reporting Caveats

- Store 5 daily sales flash reports $863.72 net sales and 0 voids; across all 8 stores (stores 1–8), total flash net sales sum to $8,601.63 with 0 voids reported per store.
- Store 5 operational POS tables cover 1,167 tickets, 2,828 ticket items ($12,626.65), and 28 Z-reports spanning 2026-08-01 to 2026-08-14.
- Flash summaries (`view_daily_sales_flash_summary_2026_08_15`) contain exactly 8 rows corresponding to stores 1 through 8.
- Register reconciliation logs (`register_reconciliations`) contain 270 rows covering 2026-08-01 through 2026-08-15 across 18 registers.