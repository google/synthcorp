# Store s01 Shift Handover Reference

Midday handover summary for store s01 at simulation timestamp 2026-08-12 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final register end-of-day balancing report logged in `pos_s01_z_reports` (33 total records). |
| Shift Template | Scheduled shift configuration (`shift_templates`) spanning morning open (05:30) through handover (13:00). |
| Drawer Reconciliation | Cash audit comparing physical drawer counts to recorded receipts in `register_reconciliations` (216 sessions). |
| Register Session | Active terminal operating window from opening float to mid-shift handover or close. |

## 2. Bespoke Metrics & Formulas

- **Average Ticket Value** = SUM(`amount`) ÷ COUNT(`pos_s01_tickets`); store s01 benchmark is $10.20 across 1,444 tickets ($14,730.84 gross revenue).
- **Tender Yield** = SUM(`amount`) ÷ COUNT(`pos_s01_tenders`); store s01 realizes $11.24 across 1,400 tender records ($15,730.92 total).
- **Drawer Cash Variance** = SUM(`variance_amount`) from `int_cash_variances`; tracked at -$19.00 across 72 shifts (averaging -$0.26 per count).
- **Tip Pool Allocation** = SUM(`amount`) ÷ COUNT(`tip_pools`); store network averages $159.22 per pool across 96 records ($15,285.18 total).

## 3. Status Encodings

| Stored value | Meaning | Counts toward active session |
| --- | --- | --- |
| `OPEN` | Active terminal session currently processing live receipts. | Yes |
| `CLOSED` | Shift concluded; terminal locked awaiting drawer drop. | No |
| `RECONCILED` | Drawer physically verified in `register_reconciliations`. | No |
| `ZREL` | Register released following daily Z-report transmission. | No |

## 4. Reporting Caveats

- `pos_s01_z_reports` contains 33 closed reports spanning 2026-08-01 through 2026-08-11; 2026-08-12 midday sessions remain open until evening close.
- Terminal sync is subject to 5 unresolved errors in `pos_sync_errors`; check local spool before reconciling variance tables.
- Staff coverage reflects parity with exactly 726 `shift_assignments` and 726 `time_punches` recorded through 2026-08-12.
- Item sales in `pos_s01_ticket_items` total 3,419 items ($15,154.70, average $4.43 per item) and precede modifier line adjustments.