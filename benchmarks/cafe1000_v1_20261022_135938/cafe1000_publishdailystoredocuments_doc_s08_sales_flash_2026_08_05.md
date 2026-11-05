# Store Daily Sales Flash Reference: Store s08 & Network

Operational window: 2026-08-01 through 2026-08-05. Evaluates store-level flash performance across registers, receipts, and Z-report reconciliations.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales recognized from completed register sessions and reconciled POS Z-reports. |
| Total Voids | Voided ticket count tracked via POS logs and register session exceptions. |
| Register Reconciliation | Session balance validation comparing tender receipts against physical drawer counts. |

## 2. Bespoke Metric Formulas & Thresholds

- **Store Daily Flash Revenue** = SUM(`zrel_net_sales`) grouped by `store_id`. Store 8 posted $839.91; network total across stores 1–8 is $6,685.92.
- **Store Void Incident Rate** = SUM(`void_count`) from flash daily summary. Across stores 1–8, flash `void_count` is 0.
- **Store s08 POS Ticket Average** = `pos_s08_tickets` gross amount ($3,061.22) / volume (334) = $9.17 per ticket.
- **POS Tender Variance Threshold** = SUM(`pos_s08_tenders` amount: $3,241.21 across 322 tenders) − SUM(`pos_s08_tickets` amount: $3,061.22 across 334 tickets); flag if reconciliation delta exceeds $0.00 without audit tag.

## 3. Flash Performance & Status Encodings

| Stored value | Meaning | Flash Net Sales ($) | Void Count | Counts in Flash |
| --- | --- | --- | --- | --- |
| `store_id = 1` | Store s01 daily flash reporting | 1,206.95 | 0 | Yes |
| `store_id = 2` | Store s02 daily flash reporting | 1,042.83 | 0 | Yes |
| `store_id = 3` | Store s03 daily flash reporting | 704.65 | 0 | Yes |
| `store_id = 4` | Store s04 daily flash reporting | 777.76 | 0 | Yes |
| `store_id = 5` | Store s05 daily flash reporting | 760.45 | 0 | Yes |
| `store_id = 6` | Store s06 daily flash reporting | 637.18 | 0 | Yes |
| `store_id = 7` | Store s07 daily flash reporting | 716.15 | 0 | Yes |
| `store_id = 8` | Store s08 daily flash reporting | 839.91 | 0 | Yes |

## 4. Reporting Caveats

- `pos_s08_z_reports` contains 8 closed Z-reports covering 2026-08-01 to 2026-08-04; real-time intraday sales for 2026-08-05 remain in unclosed register sessions.
- Flash summaries report 0 voids (`void_count = 0`), whereas underlying raw transaction logs capture enterprise voids (`receipt_voids` has 75 rows, `pos_voids_raw` has 55 rows).
- Operating time zone across all store configurations is strictly `America/Los_Angeles`.
- Store s08 ticket items total 740 lines across 334 tickets ($3,170.00 gross amount) before line item discounts and tender adjustments.