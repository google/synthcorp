# Store s06 Daily Sales Flash & ZREL Reconciliation

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Final recognized net sales released to accounting per store flash. |
| Void Count | Count of voided receipts or cancelled line transactions (`receipt_voids`). |
| Daily Sales Flash | Daily summary snapshot across stores 1–8 (`view_daily_sales_flash_summary_*`). |
| Z-Report | End-of-day register balancing record from `pos_s06_z_reports`. |

## Metric Formulas & Thresholds

- **ZREL Net Sales (s06)** = SUM(`net_amount`) for `store_id = 6`; flash value is 1037.41 (network daily total across stores 1–8 is 10276.75).
- **Daily Void Count (s06)** = COUNT(`receipt_void_id`) for `store_id = 6`; flash value is 0.
- **Store s06 Ticket Benchmark** = SUM(`pos_s06_tickets.gross_revenue`) ÷ COUNT(`ticket_id`); cumulative benchmark is $11.76 across 2,163 tickets ($25,430.41 total).
- **Store s06 Item Revenue** = SUM(`pos_s06_ticket_items.gross_revenue`); cumulative total is $26,177.85 across 5,754 items ($4.55 average ticket item).

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Released net sales revenue in flash reporting (1037.41 for s06). | Yes |
| `VOID` | Voided transactions before settlement (0 count reported for s06). | No |
| `REFUND` | Post-tender refund reversal (48 total rows, $352.00 across network). | No |

## Reporting Caveats

- Store s06 operational dataset comprises 52 Z-reports spanning 2026-08-01 through 2026-08-26; the daily flash reports a single-day snapshot.
- POS tender totals for s06 ($27,102.83 across 2,091 tenders) diverge from ticket gross ($25,430.41 across 2,163 tickets) due to tip pools and payment splits.
- All 8 reporting stores (store_id 1 to 8) returned 0 voids in the daily flash table.
- System operational clock is 2026-08-27 15:30:00; raw store POS tables cover up to 2026-08-26.