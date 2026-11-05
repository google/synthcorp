# Store s07 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register-closed net sales derived from verified daily POS Z-reports. |
| Daily Sales Flash | Operational end-of-day sales metric captured prior to GL settlement. |
| Total Void Count | Tally of cancelled transactions logged prior to payment capture. |

## Bespoke Metrics

- **ZREL Net Sales** = SUM(`net_sales`) from `pos_z_reports`. Store 7 posts $1,222.26; the 8-store network flash total is $8,815.75.
- **Void Count** = COUNT(`void_id`) from `pos_voids_raw` or `receipt_voids`. Store 7 flash threshold is 0.
- **Store Average Ticket** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets`. Store 7 baseline is $9.66 across 744 tickets ($7,188.98 gross).

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Reconciled Z-report net sales batch | Yes |
| `VOID` | Voided transaction item or receipt | No |

## Reporting Caveats

- Store 7 operates 18 register session records in `pos_s07_z_reports` spanning 2026-08-01 to 2026-08-09.
- Cumulative tender totals for Store 7 in `pos_s07_tenders` ($7,685.04 across 719 rows) diverge from ticket revenue ($7,188.98 across 744 rows) due to tips and line item modifications.
- All 8 tracked locations report a `void_count` of 0 in the flash report, whereas `receipt_voids` contains 151 total operational voids network-wide.
- Store 7 flash revenue ($1,222.26) ranks second overall among reporting units, trailing only Store 1 ($1,453.52) and Store 2 ($1,418.65).