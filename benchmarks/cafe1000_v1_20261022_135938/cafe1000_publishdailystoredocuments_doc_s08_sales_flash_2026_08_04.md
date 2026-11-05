# Store s08 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Released net sales total from closed POS register settlement batches (`pos_z_reports`). |
| Daily Sales Flash | Preliminary intra-day operational revenue summary aggregated by `store_id` before GL posting. |
| Void Count | Total voided tickets recorded during the reporting period from `pos_voids_raw`. |
| Register Reconciliation | Balancing record comparing drawer cash to POS totals in `register_reconciliations`. |

## 2. Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`pos_z_reports.net_sales`) for all closed registers per store date; Store 8 flash reports $681.91.
- **Flash Void Count** = COUNT(`pos_voids_raw.ticket_id`) where `status = 'VOID'`; all 8 stores currently report 0 voids in the flash feed.
- **Tender Variance** = SUM(`pos_s08_tenders.amount`) ($2,501.30 across 245 records) − SUM(`pos_s08_tickets.total_amount`) ($2,374.59 across 254 records).
- **Reconciliation Discrepancy** = ABS(`cash_drawer_counts.actual_amount` − `register_reconciliations.expected_amount`); 72 sessions tracked across 2026-08-01 to 2026-08-04.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | POS register daily Z-report closed and released. | Yes |
| `VOID` | Cancelled line or ticket in `pos_voids_raw` (41 system rows). | No |
| `REFUND` | Processed transaction reversal in `refunds` (8 system rows, $24.00). | No |

## 4. Reporting Caveats

- Flash figures reflect single-day snapshots ($6,531.30 combined across stores 1–8: s01 $1,079.17, s02 $1,013.13, s03 $548.83, s04 $757.80, s05 $827.38, s06 $821.73, s07 $801.35, s08 $681.91); do not match directly against multi-day table aggregates.
- Table `pos_s08_tickets` aggregates 254 tickets ($2,374.59) and 6 `pos_s08_z_reports` across the 2026-08-01 to 2026-08-03 operating window.
- `pos_voids_raw` contains 41 rows across the chain, but daily sales flash views report `void_count = 0` for all stores in this reporting cycle.
- System reconciliations span 72 rows each in `cash_drawer_counts` and `register_reconciliations`.