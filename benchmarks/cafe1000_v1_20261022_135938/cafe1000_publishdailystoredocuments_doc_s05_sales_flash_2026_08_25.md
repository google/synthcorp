# Store s05 Daily Sales Flash Reference

Operational flash reporting for Store s05 (`store_id = 5`) within the 8-store daily sales flash summary across registers and POS tables through 2026-08-25.

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register-reconciled EOD sales from Z-reports, net of tax and non-revenue line items. |
| Daily Sales Flash | Daily preliminary revenue snapshot aggregated from `view_daily_sales_flash_summary_*`. |
| Void Count | Count of voided transactions logged in `receipt_voids` or `pos_voids_raw`. |
| Register Reconciliation | Cash drawer balance match recorded in `register_reconciliations` (450 total rows). |

## 2. Metrics

- **Store s05 Flash Net Sales** = SUM(`zrel_net_sales`) for `store_id = 5`; evaluates to $1,181.91.
- **Network Flash Net Sales** = SUM(`zrel_net_sales`) across stores 1–8 ($1,617.31, $1,756.16, $1,125.74, $1,274.47, $1,181.91, $1,117.64, $1,145.89, $861.49), totaling $10,080.61.
- **Flash Void Rate** = SUM(`void_count`) ÷ COUNT(`ticket_id`); evaluates to 0.00 across all 8 flash stores (`void_count = 0`).
- **Store s05 POS Ticket Volume** = COUNT(`ticket_id`) in `pos_s05_tickets`; historical baseline comprises 2,064 records totaling $23,684.02.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash |
| --- | --- | --- |
| `ZREL` | Register Z-report reconciled revenue entry | Yes |
| `CLOSED` | Register session balanced via `register_reconciliations` | Yes |
| `OPEN` | Active session in `register_sessions` (456 total rows) | No |
| `VOID` | Cancelled order line in `pos_voids_raw` (334 total rows) | No |

## 4. Reporting Caveats

- Flash summary views (`view_daily_sales_flash_summary_*`) cover stores 1 through 8 only; franchise locations (`fr_f01`–`fr_f12`) report separately.
- Store s05 tenders in `pos_s05_tenders` total $25,132.34 across 1,998 transactions, exceeding base line item totals ($24,338.25 across 5,349 lines) due to tips and tax.
- Flash reports reflect `void_count = 0` for Store s05 despite 372 system-wide rows in `receipt_voids`.
- Operational POS data runs through 2026-08-24 across 48 Z-reports in `pos_s05_z_reports`.