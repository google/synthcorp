# Store s03 Daily Sales Flash & Reconciliation Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Revenue released from finalized POS transactions matching status code `ZREL`. |
| Void Count | Total voided transaction events registered within the flash reporting window. |
| Sales Flash | Daily preliminary revenue summary aggregated across store registers prior to GL posting. |
| Z-Report | POS terminal register closeout and reconciliation record. |

## Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) WHERE status = `'ZREL'`; Store 3 flash target is exactly 1125.74 (system 8-store flash total is 10080.60).
- **Void Count** = COUNT(`void_id`) WHERE `store_id = 3`; Store 3 flash records a threshold of 0 voids.
- **POS Ticket Average** = SUM(`gross_revenue`) ÷ COUNT(`ticket_id`) from `pos_s03_tickets`; yields $11.41 across 1,963 tickets totaling $22,395.50.
- **Tender Variance** = SUM(`amount`) in `pos_s03_tenders` ($23,736.67 across 1,889 rows) minus ticket gross ($22,395.50); must reconcile against tips and tender overages.

## Status Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `ZREL` | Released and finalized sales revenue | Yes |
| `VOID` | Cancelled register ticket or line item | No |
| `REFUND` | Post-tender reversal transaction | No |

## Reporting Caveats

- Flash figures reflect snapshot states from `view_daily_sales_flash_summary` where Store 3 reports 1125.74 net sales and 0 voids.
- `pos_s03_z_reports` spans 48 records from 2026-08-01 to 2026-08-24; tickets outside this operational window do not appear in flash batches.
- Store 3 ticket lines total 5,085 items valued at $23,042.00, which precedes item discounts and line-level adjustments.
- Register session reconciliation across the 450 system drawer counts must be validated before posting flash numbers to `fin_mart_daily_sales`.