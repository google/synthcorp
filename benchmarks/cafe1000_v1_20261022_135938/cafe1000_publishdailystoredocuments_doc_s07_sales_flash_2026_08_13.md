# Store s07 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales released upon register Z-Report close (`pos_z_reports.net_sales`). |
| Void Count | Logged transaction or item cancellations prior to tender payment (`pos_voids_raw`). |
| Register Reconciliation | Daily tender drawer settlement verified against Z-reports (`register_reconciliations`). |
| Daily Sales Flash | Daily summary report across active operational units 1–8 (`view_daily_sales_flash_summary_*`). |

## Bespoke Metric Formulas and Thresholds

- **Store s07 Flash Net Sales** = `SUM(zrel_net_sales)` for `store_id = 7`; flashes at $982.43 (network 8-store daily total: $8,088.39 across stores 1–8).
- **Daily Void Count** = `COUNT(pos_voids_raw.void_id)` for the reporting date; flashes at 0 for Store s07 (network flash total: 0).
- **Cumulative Ticket Average** = `SUM(pos_s07_tickets.ticket_amount) / COUNT(pos_s07_tickets.ticket_id)`; Store s07 averages $10.23 across 1,012 tickets ($10,354.34 gross).
- **Tender Collection Total** = `SUM(pos_s07_tenders.amount)`; Store s07 reconciles to $11,082.59 across 981 tender records.

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Z-Report released revenue record. | Yes |
| `VOID` | Cancelled line or ticket (`pos_voids_raw`, 169 network records). | No |
| `RECON` | Completed register drawer reconciliation (`register_reconciliations`, 234 records). | Yes |

## Reporting Caveats

- Flash summary views cover exactly 8 reporting locations (store_id 1 through 8), while the full store footprint contains 20 stores.
- Store s07 operates 24 Z-reports spanning 2026-08-01 through 2026-08-12; daily flash queries must specify the target date view (e.g., `view_daily_sales_flash_summary_2026_08_13`).
- Total tender amounts for Store s07 ($11,082.59) exceed raw ticket sales ($10,354.34) due to split payments and tip allocations.
- Pre-settlement voids in `pos_voids_raw` (169 rows) and `receipt_voids` (195 rows) are excluded from ZREL net totals by definition.