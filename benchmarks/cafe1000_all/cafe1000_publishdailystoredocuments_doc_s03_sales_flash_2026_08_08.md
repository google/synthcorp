# Store s03 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales extracted from register Z-reports after item discounts and line adjustments, excluding sales tax. |
| Void Count | Total count of full-ticket or line voids processed within the daily register batch. |
| Z-Report | Final register reconciliation record closing a terminal session (`pos_z_reports`, `pos_s03_z_reports`). |
| Tender Gross | Total amount collected across payment methods prior to cash drop reconciliation (`pos_s03_tenders`). |

## 2. Metric Formulas

- **Flash Net Sales** = SUM(`zrel_net_sales`) grouped by `store_id`; Store 3 evaluates to $957.06 in the flash batch.
- **Daily Void Total** = SUM(`void_count`) grouped by `store_id`; evaluates to 0 across all 8 stores in the flash batch.
- **Store Average Ticket** = `pos_s03_tickets.total` ÷ COUNT(`pos_s03_tickets.ticket_id`); evaluates to $9.25 ($5,177.25 across 560 tickets).
- **Register Over/Short** = SUM(`register_reconciliations.actual_amount` − `register_reconciliations.expected_amount`); spans 144 reconciliation records.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `ZREL` | Released daily Z-report sales total | Yes |
| `VOID` | Voided line or cancelled receipt (`receipt_voids`, `pos_voids_raw`) | No |
| `REFUND` | Settled transaction reversed post-close (`refunds`, 16 rows) | No |

## 4. Reporting Caveats

- Store 3 flash revenue is exactly $957.06 with 0 voids; the 8-store flash total is $9,104.80 with 0 total voids reported.
- Historical `pos_s03_tickets` contains 560 tickets totaling $5,177.25 across 14 Z-reports (2026-08-01 to 2026-08-07); do not confuse 7-day cumulative POS history with single-day flash feeds.
- Zero void count in the flash dataset reflects post-audit flash figures; it does not contradict raw operational tables (`receipt_voids` has 122 rows; `pos_voids_raw` has 101 rows).
- POS tender collections for Store 3 sum to $5,514.50 across 536 tender lines, exceeding ticket totals by $337.25 due to tips and cash drawer variances.