# Store s06 Shift Handover Reference

Operational handover reference for store s06 at 2026-08-22 15:30:00 across POS terminals, register reconciliations, and scheduled shifts.

## 1. Handover Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active cashier drawer assignment recorded in `register_sessions` and counted in `cash_drawer_counts`. |
| Z-Report | Final end-of-day register reconciliation record stored in `pos_s06_z_reports` (42 rows logged). |
| Midday Handover | Staff and drawer transition between the opening shift template (05:30) and afternoon shift (13:00). |
| Tender Split | Ticket payment distribution across payment types logged in `pos_s06_tenders`. |

## 2. Bespoke Metrics & Thresholds

- **Ticket Average** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s06_tickets`; store baseline is $11.20 (1,775 tickets totaling $19,887.96).
- **Line Item Ratio** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) using `pos_s06_ticket_items` and `pos_s06_tickets`; baseline is 2.54 items/ticket (4,514 lines totaling $20,481.75).
- **Tender Variance** = SUM(`amount`) from `pos_s06_tenders` ($21,169.40 across 1,712 tenders, avg $12.37) minus SUM(`amount`) from `pos_s06_tickets` ($19,887.96).
- **Drawer Reconciliation Delta** = `actual_count` − `expected_amount` from `cash_drawer_counts` and `register_reconciliations`.

## 3. Status Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `OPEN` | Active drawer session currently assigned to a cashier. | Yes |
| `CLOSED` | Shift ended, drawer counted, and posted to `cash_drawer_counts`. | Yes |
| `RECONCILED` | Balanced drawer entry confirmed in `register_reconciliations`. | Yes |
| `ZREL` | Reconciled zero-variance report state in loyalty and tender audits. | Yes |

## 4. Reporting Caveats

- `pos_s06_z_reports` contains 42 finalized daily reports covering 2026-08-01 through 2026-08-21; the 2026-08-22 midday cycle remains unclosed at 15:30:00.
- Shift handovers align to `shift_templates` spanning 05:30 opening to 13:00 midday turnover; do not aggregate shift punches across the 13:00 boundary.
- Overall network drawer tables show 402 `register_sessions` but only 396 `cash_drawer_counts` and `register_reconciliations`, reflecting 6 pending unclosed sessions.
- Tender revenue ($21,169.40) exceeds ticket item gross ($19,887.96) due to tip line items and tax additions logged in `pos_s06_tenders`.