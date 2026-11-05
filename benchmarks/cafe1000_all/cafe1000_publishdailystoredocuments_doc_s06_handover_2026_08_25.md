# Store s06 Shift Handover Reference Note

Operational handover guide for store s06 as of simulation timestamp 2026-08-25 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or closed drawer lifecycle in `register_sessions`; s06 maps across 24 network registers. |
| Z-Report | Final end-of-day register balancing report in `pos_s06_z_reports` (48 total historical batches). |
| Tender Reconciliation | Alignment between POS tender records (`pos_s06_tenders`) and gross sales (`pos_s06_tickets`). |
| Midday Handover | Shift transition window spanning scheduled template shifts (05:30 opening to 13:00 changeover). |

## 2. Metric Formulas & Thresholds

- **Ticket Gross Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.total_amount`). Baseline cumulative totals: $24,843.40 across 1,946 tenders vs. $23,274.10 across 2,012 tickets.
- **Average Item Revenue** = SUM(`pos_s06_ticket_items.amount`) ÷ COUNT(`pos_s06_ticket_items`). Benchmark is exactly $4.54 across 5,275 item records ($23,973.20 gross).
- **Cash Drawer Variance** = SUM(`bb_tbl_drawer_count.actual_amount`) − SUM(`bb_tbl_drawer_count.expected_amount`). Evaluated against network baseline of 204 audits ($108,600.00 total drawer volume).
- **Comp / Void Threshold** = Comp or void ratio must not exceed 2.0% of daily transactions; evaluated against network `receipt_voids` (372 records) and refunds (48 records, $352.00).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Shift Revenue |
| --- | --- | --- |
| `OPEN` | Active register session currently accepting customer tickets. | Yes |
| `CLOSED` | Balanced session with generated reconciliation and drawer counts. | Yes |
| `ZREL` | Standard settled loyalty/tender transaction status. | Yes |
| `VOID` | Cancelled pre-tender transaction line logged in `pos_voids_raw`. | No |

## 4. Reporting Caveats

- Store s06 operational POS tickets total 2,012 records through 2026-08-24; midday 2026-08-25 interim batches remain in raw buffer tables.
- Cross-channel delivery orders (`dd_orders` = 1,400 rows, `ue_orders` = 1,362 rows) settle centrally via external payout batches and do not balance into in-store cash drawers.
- Shift staffing schedules map to 9 store shift templates spanning 05:30 to 13:00; break records must strictly match time punch pairs (1,527 store punches recorded).
- Drawer cash reconciliations run on America/Los_Angeles business day cutoff; Z-reports generate after register sessions close.