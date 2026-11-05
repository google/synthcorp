# Head Office Consolidated Operations Review - Week Ending 2026-08-21 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Net Sales | POS ticket total excluding tax from `receipts` (`net_sales`). |
| Franchise Sales Report | Daily store summary submitted via `franchise_daily_sales_reports` (240 rows, $13,976.00 total). |
| Wholesale Order | B2B coffee contract shipment recorded in `wholesale_orders` (197 orders, $59,100.00 gross). |
| ZREL | Zero-revenue loyalty reward or promotional scan captured in member audit views. |

## Bespoke Metric Formulas and Thresholds

- **Consolidated Net Sales** = SUM(`net_sales`) from `receipts`; Week Ending 2026-08-21 hit $66,034.35 across 5,299 receipts.
- **Effective Tax Rate** = `tax_collected` ÷ `net_sales`; benchmark is 8.50% (Week ending 2026-08-21 logged $5,614.02 tax on $66,034.35 net sales).
- **Company Store Average Ticket** = SUM(`gross_amount`) ÷ COUNT(`receipt_id`) in `receipts`; portfolio average is $11.05 ($178,032.88 total across 16,112 receipts).
- **Franchise Daily Ticket** = SUM(`gross_sales`) ÷ COUNT(`report_id`) in `franchise_daily_sales_reports`; average threshold is $58.23.

## Status Encodings

| Stored Value | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `COMPLETED` | Fully tendered POS ticket in `receipt_payments` (15,551 rows). | Yes |
| `VOID` | Cancelled order before settlement in `receipt_voids` (316 rows). | No |
| `REFUND` | Post-tender reversal in `refunds` (40 rows, $264.00 gross). | No |
| `ZREL` | Zero-balance member redemptions tracked via `view_member_zrel_count`. | No |

## Reporting Caveats

- Franchise reporting covers 12 franchisees across 240 reports ending 2026-08-20; 2026-08-21 franchise daily sales remain unsubmitted.
- Store performance tracks 26 stores across 3 regions and 6 districts operating in timezone `America/Los_Angeles`.
- Historical weekly net sales progression: Week Ending 2026-08-07 ($47,685.81; 5,137 receipts), Week Ending 2026-08-14 ($60,665.80; 5,124 receipts), Week Ending 2026-08-21 ($66,034.35; 5,299 receipts).
- Online fulfillment and deliveries are tracked separately across 4,590 `online_orders` ($39,193.25) and must not be double-counted against counter `receipts`.