# Store s05 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Release status indicating certified register close net revenue reconciled to POS terminal feeds. |
| Daily Sales Flash | Daypart or end-of-day preliminary net sales aggregation across active store registers before ledger post. |
| Register Reconciliation | Balancing session verifying physical cash drawer counts, card batches, and terminal session tenders. |
| Void Count | Sum of pre-settlement cancelled transactions logged in `pos_voids_raw` or `receipt_voids`. |

## Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.amount`) − SUM(`pos_discounts_raw.amount`) on closed registers; Store 5 posts $827.38 in the daily flash.
- **Ticket Gross Total** = SUM(`pos_s05_tickets.total_amount`); Store 5 accumulates $2,303.49 across 261 tickets (average ticket $8.83).
- **Register Tender Total** = SUM(`pos_s05_tenders.amount`); Store 5 tallies $2,424.07 across 249 tender records (average $9.74).
- **Void Count Threshold** = COUNT(`receipt_voids.void_id`) per store session; flash threshold is 0 voids (Store 5 logged 0 voids against network total 60 voids).

## Status Encodings

| Stored value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Certified Z-Report register release. | Yes |
| `VOID` | Voided receipt or ticket item; excluded prior to register closure. | No |
| `REFUND` | Settled return logged in `refunds` (8 system records, $24.00 total). | No |

## Reporting Caveats

- Store 5 daily flash net sales of $827.38 reflects a single-day reporting slice; multi-day `pos_s05_z_reports` cover 6 records from 2026-08-01 to 2026-08-03.
- Network daily flash extracts report 0 voids across all 8 stores (store 1: $1,079.17; store 2: $1,013.13; store 3: $548.83; store 4: $757.80; store 5: $827.38; store 6: $821.73; store 7: $801.35; store 8: $681.91).
- Register reconciliations contain 72 rows spanning 2026-08-01 to 2026-08-04; open register sessions on 2026-08-04 remain unreconciled.
- In Store 5, item-level revenue from 559 `pos_s05_ticket_items` records totals $2,375.75 ($4.25 average ticket item) prior to discount adjustments.