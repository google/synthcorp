# Head Office Consolidated Chain Sales Flash Reference

Operational state as of 2026-08-22 16:00:00 across 26 stores, 3 regions (North, South, Central), and 12 franchisees.

## Terminology

| Term | Definition |
| --- | --- |
| Flash Sales Report | Preliminary chain sales snapshot assembled daily at the 16:00:00 cutoff. |
| ZREL Subtotal | Net company-store sales extracted from register close reports (`pos_z_reports`). |
| In-Hand Report | Franchise daily report submitted to `franchise_daily_sales_reports` strictly before 16:00:00. |
| Late Report | Franchise sales record received after 16:00:00; excluded from the flash and rolled into the next cycle. |

## Bespoke Metric Formulas & Thresholds

- **Company Store Net Sales** = SUM(`net_amount`) from `pos_z_reports` filtered by `report_type = 'ZREL'` for company-owned locations.
- **Franchise Net Sales Subtotal** = SUM(`net_sales`) from `franchise_daily_sales_reports` WHERE `submitted_at < '2026-08-22 16:00:00'`.
- **Chain Net Sales Flash** = Company Store Net Sales (North + South + Central) + Franchise Net Sales Subtotal (in-hand reports).
- **Submission Cutoff** = Exact timestamp `2026-08-22 16:00:00`; records where `submission_time >= 16:00:00` evaluate to status `LATE`.

## Status Code Encodings

| Stored value | Meaning | Counts in 16:00 Flash |
| --- | --- | --- |
| `ZREL` | Valid register daily Z-report net total. | Yes |
| `ON_TIME` | Franchise sales record submitted prior to 16:00:00. | Yes |
| `LATE` | Franchise submission arriving at or after 16:00:00. | No |
| `PENDING` | Store report not yet transmitted at flash generation. | No |

## Reporting Caveats

- `franchise_daily_sales_reports` contains 252 historical rows totaling $14,688.00; reports timestamped past 16:00:00 are never backfilled into the current flash snapshot.
- Company registers report into 3 regions across 6 districts; unmapped company stores default to Central region staging.
- Receipts voided prior to Z-generation (`receipt_voids` count = 330) are excluded by POS registers before reporting `ZREL`.
- Wholesale invoices (`wholesale_invoices` count = 203, $60,900.00) and web orders (`web_orders` count = 837) are non-retail channels and excluded from the chain store flash.