# Store s01 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal operating window recorded in `register_sessions` (420 network-wide rows). |
| Midday Handover | Shift change aligned with template transition at 13:00 (`shift_templates`). |
| Drawer Reconciliation | Cash audit linking `cash_drawer_counts` (414 rows) to `register_reconciliations` (414 rows). |
| Z-Report | POS end-of-day register balancing record stored in `pos_s01_z_reports` (66 store rows). |

## Bespoke Metric Formulas and Thresholds

- **Store s01 Average Ticket** = SUM(`pos_s01_tickets.total_amount`) / COUNT(`pos_s01_tickets.ticket_id`); baseline is $11.24 across 2,862 tickets ($32,166.89 gross).
- **Tender Balancing Variance** = SUM(`pos_s01_tenders.tender_amount`) - SUM(`pos_s01_ticket_items.item_amount`); Store s01 baseline yields $34,303.75 across 2,776 tenders vs $33,127.50 across 7,305 items.
- **Drawer Discrepancy Threshold** = ABS(`cash_drawer_counts.closing_amount` - `cash_drawer_counts.expected_amount`); system-wide net cash variance baseline is $0.00 across 128 daily audits in `rpt_cash_variance_daily`.
- **Tip Pool Coverage** = SUM(`tip_pools.total_amount`) / COUNT(`tip_pools.pool_id`); baseline is $170.91 per pool across 184 records ($31,447.10 total).

## Status Encodings and Operational Codes

| Stored value | Meaning | Counts toward active shift |
| --- | --- | --- |
| `05:30` | Earliest morning shift template start in `shift_templates`. | Yes |
| `13:00` | Latest midday shift template start in `shift_templates`. | Yes |
| `America/Los_Angeles` | Canonical timezone operating store s01 in `stores` and `dim_store`. | Yes |
| `Z_REPORT` | Settled register session state finalized in `pos_s01_z_reports`. | No |

## Reporting Caveats

- Store s01 Z-reports in `pos_s01_z_reports` span 2026-08-01 through 2026-08-22 (66 rows); midday handover on 2026-08-23 15:30:00 reflects open register sessions prior to daily Z-generation.
- Exactly 414 reconciliations exist in `register_reconciliations` across 420 sessions in `register_sessions`, leaving 6 active or unclosed sessions.
- Staffing coverage in `shift_assignments` (1,404 rows) maps 1:1 with `time_punches` (1,404 rows) and `break_records` (1,404 rows) across the window 2026-08-01 to 2026-08-23.
- Network voids in `receipt_voids` (345 rows) operate independently from cash refunds in `refunds` (40 transactions totaling $264.00, averaging $6.60).