# Bean Barn BarnTill Audit and PayNorth Export Reference

Operational snapshot as of 2026-08-19 17:00:00 across 6 stores, 6 terminals, and 18 cashiers.

## 1. Terminology

| Term | Definition |
| --- | --- |
| BarnTill Ticket | Transaction entity in `bb_tbl_ticket` (13,344 lifetime rows, $116,520.50 gross). |
| Staged Tender | Staged register settlement in `stg_bb_tenders` (595 rows, $6,999.50 gross). |
| Drawer Count | End-of-shift till verification in `bb_tbl_drawer_count` (144 rows, $81,600.00 gross). |
| PayNorth Run | Payroll disbursement batch in `bbpay_pay_run` (2 batches, $84,950.00 gross). |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`bb_tbl_ticket.total_amount`) ÷ COUNT(`bb_tbl_ticket.ticket_id`); baseline is $8.73 across 13,344 tickets.
- **Export Line Depth** = COUNT(`bb_tbl_ticket_line.line_id`) ÷ COUNT(`bb_tbl_ticket.ticket_id`); tracks at 1.61 lines/ticket (21,462 lines vs. 13,344 tickets).
- **Tender-to-Ticket Ratio** = SUM(`stg_bb_tenders.amount`) ÷ SUM(`stg_bb_tickets.amount`); evaluates to 1.072 ($6,999.50 tenders vs. $6,526.88 ticket base).
- **Average Drawer Settlement** = SUM(`bb_tbl_drawer_count.amount`) ÷ COUNT(`bb_tbl_drawer_count.count_id`); standard shift settlement is $566.67.

## 3. Classification Encodings

| Stored Category | Entity Reference | Total Records | Counts in Export |
| --- | --- | --- | --- |
| `void_reason` | `bb_tbl_void_reason` | 4 codes | Yes |
| `comp_reason` | `bb_tbl_comp_reason` | 4 codes | Yes |
| `earning_code` | `bbpay_earning_code` | 3 codes | Yes |
| `deduction_code` | `bbpay_deduction_code` | 4 codes | Yes |

## 4. Reporting Caveats

- Store export tables (`bb_bb01` to `bb_bb06`) contain trading data exclusively for 2026-08-15 through 2026-08-18 (595 tickets); 2026-08-19 remains unexported.
- `bbpay_pay_run` records cover 2 pay runs between 2026-08-08 and 2026-08-15; `bbpay_pay_stub` contains 0 rows.
- Discounts are unpopulated in export staging: `stg_bb_discounts` and `bb_tbl_ticket_discount` contain 0 records.
- Product reconciliation maps 40 items via `bb_item_to_product_xref` and 100 merged customer accounts via `bb_tbl_customer_merge_map`.