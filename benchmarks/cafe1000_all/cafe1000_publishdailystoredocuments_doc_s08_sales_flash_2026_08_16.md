# Store s08 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue finalized on register Z-reports and released for financial reporting. |
| Void Count | Total count of voided receipts or lines recorded in `receipt_voids` prior to tender. |
| Daily Sales Flash | Daily operational summary generated across 8 active corporate stores (stores 1–8). |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`pos_z_reports.net_sales`) from reconciled register sessions; Store 8 flash net sales is $1,061.94.
- **Void Count** = COUNT(`receipt_voids.void_id`) associated with the store date; Store 8 flash void count is 0.
- **Average Ticket (Store 8 Historical)** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`ticket_id`); cumulative POS window evaluates to $10.41 across 1,339 tickets.

## Status Encodings

| Stored Value | Meaning | Counts in ZREL Net Sales |
| --- | --- | --- |
| `ZREL` | Released register reconciliation from closed POS Z-reports. | Yes |
| `VOID` | Cancelled order before tender logged in `receipt_voids`. | No |
| `REFUND` | Post-tender reversal logged in `refunds` (32 total company records). | Deducted |

## Store Flash Distribution

| Store ID | ZREL Net Sales | Void Count |
| --- | --- | --- |
| 1 | $1,342.35 | 0 |
| 2 | $1,256.91 | 0 |
| 3 | $913.71 | 0 |
| 4 | $1,046.34 | 0 |
| 5 | $1,073.57 | 0 |
| 6 | $997.60 | 0 |
| 7 | $1,119.40 | 0 |
| 8 | $1,061.94 | 0 |

## Reporting Caveats

- Flash figures reflect single-day snapshots; Store 8 full POS history contains 1,339 tickets ($13,932.49) and 30 Z-reports.
- Zero void count (`void_count = 0`) across all 8 stores indicates no register voids occurred during this specific reporting date.
- Reconciliation requires pairing POS Z-reports against `register_reconciliations` (288 rows system-wide) and `cash_drawer_counts` (288 rows).
- Only stores 1 through 8 participate in the daily flash table; remaining property leases (26 properties total) do not post to POS flash views.