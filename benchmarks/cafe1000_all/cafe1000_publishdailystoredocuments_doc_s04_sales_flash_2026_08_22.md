# Store s04 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales released from register Z-reports, excluding sales tax and net of applied discounts. |
| Daily Sales Flash | Preliminary end-of-day store performance summary rolled up across registers. |
| Void Count | Total count of voided receipts or lines recorded prior to tender finalization. |
| Register Reconciliation | Matching cash drawer counts and card batch settlements against POS Z-reports. |

## 2. Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`net_amount`) from `pos_z_reports` for finalized sessions; Store 4 (`store_id = 4`) reports exactly `1153.87` for the flash date.
- **Void Count** = COUNT(`void_id`) from `receipt_voids` or `pos_voids_raw`; Store 4 reports `0`.
- **Tender Variance** = SUM(`tender_amount`) from `pos_s04_tenders` minus SUM(`ticket_amount`) from `pos_s04_tickets`; Store 4 totals are $20,511.93 (1,683 tenders) versus $19,412.15 (1,758 tickets).
- **Average Ticket Item Size** = SUM(`price`) / COUNT(`item_id`) reading `pos_s04_ticket_items`, averaging $4.51 across 4,434 items.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Flash |
| --- | --- | --- |
| `ZREL` | Released register daily sales total from verified Z-report | Yes |
| `CLOSED` | Fully reconciled drawer session in `register_reconciliations` | Yes |
| `VOID` | Cancelled transaction captured in `receipt_voids` | No |
| `SYNC_ERR` | POS communication error in `pos_sync_errors` (10 rows) | No |

## 4. Reporting Caveats

- Store 4 flash sales ($1,153.87, 0 voids) belongs to an 8-store cohort where all stores currently show `void_count = 0`.
- Store 4 historical register archives (`pos_s04_z_reports`) cover 42 records spanning 2026-08-01 to 2026-08-21.
- All 26 store locations operate under the America/Los_Angeles timezone; reconciliations close relative to local midnight.
- Across the 8 stores, Store 2 has the highest flash revenue ($1,798.90) and Store 8 the lowest ($998.13).