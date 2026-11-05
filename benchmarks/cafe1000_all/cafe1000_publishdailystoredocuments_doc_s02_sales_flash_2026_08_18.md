# Store s02 Daily Sales Flash & ZREL Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Electronic net sales from register closing batches. |
| Daily Sales Flash | Preliminary intra-day/daily net revenue summary across stores 1–8. |
| Ticket Void | Canceled transaction recorded in `receipt_voids` or `pos_voids_raw` prior to tender. |
| Z-Report | Final end-of-day register reconciliation report in `pos_s02_z_reports`. |

## Metric Formulas

- **ZREL Net Sales** = SUM(`net_amount`) from `pos_z_reports` / daily flash view; Store 2 flash value is 1707.57 (network total: 9087.56 across 8 stores).
- **Daily Void Count** = COUNT(`receipt_void_id`) from `receipt_voids`; Store 2 flash value is 0.
- **Store Average Ticket** = Gross sales ÷ ticket count from `pos_s02_tickets`; Store 2 baseline is $10.54 ($22,475.18 across 2,132 tickets).
- **Tender Realization** = SUM(`tender_amount`) from `pos_s02_tenders`; Store 2 totals $23,814.62 across 2,049 tenders.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Closed and balanced register Z-report entry | Yes |
| `VOID` | Cancelled line or ticket in `receipt_voids` | No |
| `REFUND` | Settled return logged in `refunds` (32 rows system-wide) | No |
| `OPEN` | Active unclosed register session in `register_sessions` | No |

## Reporting Caveats

- Store s02 reports `zrel_net_sales` of 1707.57 and `void_count` of 0; store 2 is the highest revenue unit among all 8 flash stores.
- Store s02 has 51 entries in `pos_s02_z_reports` covering 2026-08-01 to 2026-08-17; daily flash summary views extend through 2026-08-18.
- Ticket item counts in `pos_s02_ticket_items` total 5,144 rows ($23,198.50, avg $4.51), diverging from tendered receipts ($23,814.62) due to tips and line adjustments.
- System-wide void logs contain 270 rows in `receipt_voids` and 238 in `pos_voids_raw`; zero daily voids on flash indicates no post-ring register cancellations occurred for that business day.