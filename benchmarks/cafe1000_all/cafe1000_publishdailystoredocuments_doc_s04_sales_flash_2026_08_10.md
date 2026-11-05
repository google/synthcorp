# Store s04 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Released Z-report register sales net of item discounts, promotions, and sales tax. |
| Daily Sales Flash | Fast-close daily summary capturing POS register performance and void activity. |
| Void Count | Total number of voided items or cancelled tickets prior to tender finalization. |
| Register Reconciliation | End-of-day drawer balancing verifying physical and card tenders against Z-reports. |

## 2. Metric Formulas & Values

- **Store s04 ZREL Net Sales** = SUM(`net_sales`) from `pos_s04_z_reports` filtered by status `ZREL`: reads $947.49 for store 4.
- **Store s04 Void Count** = COUNT(`void_id`) from `receipt_voids` or `pos_voids_raw`: reads 0 for store 4.
- **Flash Network Revenue** = SUM(`zrel_net_sales`) across stores 1–8: $8,815.75 ($1,453.52 + $1,418.65 + $873.50 + $947.49 + $955.50 + $1,043.62 + $1,222.26 + $901.21).
- **Flash Network Voids** = SUM(`void_count`) across stores 1–8: 0 total voids.
- **Store s04 Cumulative POS Volume** = SUM(`total_amount`) from `pos_s04_tickets`: $7,795.96 across 784 tickets, 1,828 line items, and 741 tenders in 18 Z-reports.

## 3. Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `ZREL` | Z-report released and reconciled for financial reporting. | Yes |
| `VOID` | Voided line item or ticket cancelled before tender. | No |

## 4. Reporting Caveats

- Flash figures reflect snapshot table metrics (`zrel_net_sales = 947.49`, `void_count = 0` for store 4); do not combine with multi-day ticket totals ($7,795.96 across 784 tickets).
- Voids in `pos_voids_raw` (131 network-wide) do not count toward ZREL net sales.
- Third-party delivery sales from `dd_orders` (580 rows) and `ue_orders` (519 rows) settle separately and are excluded from POS register flash totals.
- Register reconciliations require matching card processing batches (80 batches, $76,369.78) to POS tenders before GL journal release.