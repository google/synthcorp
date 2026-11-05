# Store s01 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal operating period in `register_sessions` (198 chain records, 2026-08-01 to 2026-08-11). |
| Shift Template | Scheduled shift coverage block in `shift_templates` spanning 05:30 to 13:00. |
| Cash Drawer Reconciliation | Terminal cash balancing event recorded in `register_reconciliations` (198 records). |
| Z-Report | Final daily register closure summary; Store s01 has 30 rows in `pos_s01_z_reports`. |

## 2. Metrics & Handover Thresholds

- **Cash Variance** = `actual_amount` - `expected_amount` in `cash_drawer_counts`; network accumulated -$20.00 across 54 rows in `int_cash_variances`.
- **Average Ticket Value** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) in `pos_s01_tickets`; s01 baseline is $10.04 across 1,319 tickets ($13,245.16 total).
- **Average Item Revenue** = SUM(`price`) ÷ COUNT(`item_id`) in `pos_s01_ticket_items`; s01 average is $4.42 across 3,084 line items ($13,620.75 total).
- **Staffing Completion Ratio** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`); exactly 1.0 across 663 scheduled shifts and punches.

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Reconciled register batch verified in member ledger. | Yes |
| `void` | Cancelled transaction recorded in `receipt_voids` (166 rows). | No |
| `unpaid` | Ticket generated without processed tender in `receipt_payments`. | No |
| `free_drink` | Promotional item redemption recorded in `promotion_redemptions`. | No |

## 4. Reporting Caveats

- `pos_s01_z_reports` only contains closures through 2026-08-10 (30 records); 2026-08-11 midday sessions remain open as of 15:30:00.
- `pos_s01_tenders` records 1,277 transactions ($14,118.90) against 1,319 tickets ($13,245.16), reflecting multi-item split tenders and unpaid tickets.
- Exactly 3 sync errors exist in `pos_sync_errors` and must be cleared before evening register closure.
- Environmental health inspection conducted on 2026-08-10 10:00:00 generated 3 findings in `inspection_findings` on 2026-08-11.