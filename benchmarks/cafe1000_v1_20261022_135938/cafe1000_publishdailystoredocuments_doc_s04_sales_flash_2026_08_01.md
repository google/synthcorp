# Store s04 Daily Sales Flash Reference

Operational date: 2026-08-01 across corporate retail locations.

## Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue recognized from completed register sessions after promotional discounts and tax exclusions. |
| Total Voids | Voided line items or transactions recorded via `receipt_voids` (16 total chain-wide). |
| Sales Flash | Preliminary end-of-day register aggregation populated into `view_daily_sales_flash_summary_2026_08_01`. |
| Drawer Reconciliation | Variance check between closing physical tender counts and POS system expected totals in `register_reconciliations`. |

## Metrics & Bespoke Formulas

- **Store s04 Flash Revenue**: $890.80 derived from `daily_sales_summary` or `view_daily_sales_flash_summary_2026_08_01` (`store_id = 4`). Chain-wide 8-store flash total is $7,258.95.
- **Void Incident Count**: Count of records in `receipt_voids` mapped to the store's register sessions; Store s04 recorded 0 voids.
- **Average Receipt Ticket**: `SUM(receipts.total_amount) / COUNT(receipts.receipt_id)` = $9.32 across 793 total transactions ($7,389.32 total receipts gross revenue).
- **Payment Reconciliation Coverage**: 761 payments logged in `receipt_payments` totaling $7,854.30 across 18 active register sessions.

## Store Flash Summary (2026-08-01)

| Store ID | Stored Code | ZREL Net Sales | Void Count | Counts in Flash |
| --- | --- | --- | --- | --- |
| 1 | Store s01 | $1,357.58 | 0 | Yes |
| 2 | Store s02 | $1,030.94 | 0 | Yes |
| 3 | Store s03 | $847.34 | 0 | Yes |
| 4 | Store s04 | $890.80 | 0 | Yes |
| 5 | Store s05 | $846.95 | 0 | Yes |
| 6 | Store s06 | $672.99 | 0 | Yes |
| 7 | Store s07 | $820.30 | 0 | Yes |
| 8 | Store s08 | $772.03 | 0 | Yes |

## Reporting Caveats

- Flash figures reflect preliminary register close reads (`register_reconciliations`, 18 rows); they precede general ledger settlement entries in `journal_entries`.
- All 16 chain voids logged in `receipt_voids` occurred outside of closed standard terminal drawer flash summaries (reported `void_count = 0` per store flash view).
- Delivery partner sales (`dd_orders` = 47 rows, `ue_orders` = 49 rows) reconcile via 3rd-party payout workflows and are excluded from register drawer cash counts.