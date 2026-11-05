# Store s07 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted from finalized POS Z-reports (`pos_z_reports`), net of discounts and taxes. |
| Total Void Count | Count of voided ticket events (`pos_voids_raw`) recorded within the store's operating day. |
| Daily Sales Flash | Fast-close daily performance summary from `view_daily_sales_flash_summary_2026_08_01`. |
| Register Reconciliation | Session balance between recorded tenders and verified cash drawer counts (`register_reconciliations`). |

## Bespoke Metric Formulas

- **Store ZREL Net Sales**: SUM(`net_amount`) from POS Z-reports where status is `ZREL`. Store 7 (s07) reports 755.10.
- **Store Flash Void Count**: COUNT(`void_id`) from `pos_voids_raw` mapped to store tickets; Store 7 reports 0 voids.
- **Average Ticket Gross (s07)**: SUM(`pos_s07_tickets.gross_total`) ÷ COUNT(`pos_s07_tickets.ticket_id`) = $9.11 across 90 tickets ($820.30 total gross).
- **Tender Variance**: SUM(`pos_s07_tenders.amount`) − SUM(`pos_s07_tickets.amount`); for s07, 88 tenders yield $890.03 against $820.30 gross ticket value.

## Status Encodings

| Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `ZREL` | Z-report released and verified for daily flash reporting | Yes |
| `CLOSED` | Register session reconciled (`register_reconciliations`) | Yes |
| `VOID` | Cancelled line or transaction (`pos_voids_raw`) | No |
| `ACTIVE` | Unreconciled or open terminal session | No |

## Reporting Caveats

- Store s07 net sales ($755.10) reconcile against 2 Z-reports (`pos_s07_z_reports`), 90 tickets, and 203 ticket items ($844.25 item gross).
- POS tender volume for s07 records 88 rows totaling $890.03; the difference against net sales reflects tips and sales taxes.
- Flash reporting spans 8 stores with 0 total voids: s01 ($1,275.24), s02 ($1,123.57), s03 ($696.91), s04 ($693.78), s05 ($616.10), s06 ($790.87), s07 ($755.10), and s08 ($718.30).
- System-wide reconciliation contains 36 `register_reconciliations` rows; audits must reconcile against `cash_drawer_counts` before posting final GL entries.