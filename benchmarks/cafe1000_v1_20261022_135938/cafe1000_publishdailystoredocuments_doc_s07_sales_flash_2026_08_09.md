# Store s07 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL | Z-Report Released net sales audited from closed POS register shifts. |
| Sales Flash | Daily preliminary revenue roll-up generated prior to general ledger reconciliation. |
| Register Reconciliation | Session balance comparison of physical cash drawer counts against expected drawer tenders. |
| Void Count | Frequency of cancelled line items or rejected tickets recorded in register logs. |

## 2. Metric Formulas & Thresholds

- **Store ZREL Net Sales**: SUM(`zrel_net_sales`) from `view_daily_sales_flash_summary_2026_08_08`; store_id 7 equals 805.05.
- **Store Total Void Count**: SUM(`void_count`) from `view_daily_sales_flash_summary_2026_08_08`; store_id 7 equals 0.
- **Average Ticket Size**: SUM(`total_amount`) / COUNT(`ticket_id`) from `pos_s07_tickets`; store_id 7 benchmark is $9.52 ($6,343.41 across 666 tickets).
- **Cash Variance Threshold**: `actual_amount` - `expected_amount` from `register_reconciliations`; must equal $0.00 across all 162 register sessions.

## 3. Status Encodings

| Stored value | Meaning | Counts toward sales flash |
| --- | --- | --- |
| `ZREL` | Z-Report released and settled transaction | Yes |
| `COMP` | Complimentary item promotion | No |
| `VOID` | Cancelled line item before tender settlement | No |
| `OPEN` | Active register session awaiting Z-report close | No |

## 4. Reporting Caveats

- Store s07 reports $805.05 ZREL net sales and 0 voids; network flash covers 8 operational stores (store_id 1 through 8).
- Store s07 POS totals record 666 tickets ($6,343.41), 1,502 ticket items ($6,538.10), and 645 tenders ($6,811.52).
- Operational window for `pos_s07_z_reports` spans 16 reports from 2026-08-01 to 2026-08-08.
- Flash summaries exclude wholesale invoices (85 records, $25,500.00) and web orders (341 records, $16,902.00).