# Store s03 Daily Sales Flash & Revenue Reconciliation

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | POS register end-of-day revenue net of tax, line discounts, and voids. |
| Total Void Count | Sum of cancelled ticket and line events prior to payment settlement. |
| Daily Sales Flash | Same-day operational revenue summary compiled before GL journal posting. |
| Z-Report | Terminal end-of-day balancing record stored in POS closure tables. |

## Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from daily store flash extracts; Store s03 target flash is $942.37 (network 8-store flash total is $9,965.83).
- **Store Void Count** = COUNT(`void_id`) from POS logs; store_id 3 flash threshold is exactly 0 voids.
- **Ticket Average** = SUM(`gross_amount`) / COUNT(`ticket_id`) from `pos_s03_tickets`; operational baseline is $10.60 across 1,290 tickets ($13,673.31 total).
- **Ticket Item Average** = SUM(`item_amount`) / COUNT(`item_id`) from `pos_s03_ticket_items`; operational baseline is $4.48 across 3,147 items ($14,098.00 total).

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Reconciled register closure status | Yes |
| `CLOSED` | Settled register session in `register_sessions` | Yes |
| `VOID` | Cancelled line or ticket item in `receipt_voids` | No |
| `REFUND` | Settled return transaction in `refunds` | No |

## Reporting Caveats

- `pos_s03_z_reports` contains 32 closure records spanning 2026-08-01 through 2026-08-16; flash metric $942.37 reflects single-day slice for store_id 3.
- Tender settlement in `pos_s03_tenders` totals $14,542.28 (1,243 records), which diverges from ticket gross ($13,673.31) due to tips and split payments.
- All 8 tracked stores in the flash dataset report `void_count = 0`; any non-zero void log in `receipt_voids` requires secondary reconciliation.
- External delivery aggregations (`ext_dd_reconciliation_20260805`, `ext_ue_reconciliation_20260805`) are separate from in-store POS Z-reports.