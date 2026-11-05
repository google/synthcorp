# Store s04 Shift Handover Reference Note

Operational status as of 2026-08-04 15:30:00. Register, coverage, and midday handover summary for Store s04 across the active operational window (2026-08-01 through 2026-08-04).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational transition window between morning (05:30) and afternoon shifts. |
| Register Session | Active POS cashier lifecycle linked to drawer assignment (`register_sessions`). |
| Z-Report | Final end-of-day register closing and balancing report (`pos_s04_z_reports`). |
| Cash Reconcile | Compares `cash_drawer_counts` against expected tenders in `register_reconciliations`. |

## 2. Bespoke Metric Formulas & Thresholds

- **POS Ticket Total** = SUM(`amount`) in `pos_s04_tickets` ($2,461.30 across 251 tickets; average $9.81).
- **Register Tender Capture** = SUM(`amount`) in `pos_s04_tenders` ($2,592.01 across 235 tenders; average $11.03).
- **Line Item Yield** = SUM(`line_amount`) in `pos_s04_ticket_items` ($2,532.50 across 582 items; average $4.35).
- **Grinder Calibration Threshold** = Must read between 18.0 and 38.0 dial setting; evaluated during setup and midday shift change across 64 system calibration logs.

## 3. Register & Shift Status Codes

| Stored Value | Meaning | Counts Toward Shift Balances |
| --- | --- | --- |
| `Z_REPORT` | Closed register batch with balancing totals; 6 reports stored for s04 (2026-08-01 to 2026-08-03). | Yes |
| `OPEN` | Current register session active past midday handover up to 2026-08-04 15:30:00. | Yes |
| `VOID` | Voided transaction line (`receipt_voids` / `pos_voids_raw`); excluded from gross tender. | No |
| `REFUND` | Customer refund entry (`refunds`); deducted from register net cash balance. | No |

## 4. Reporting Caveats

- `pos_s04_z_reports` contains 6 closing records covering 2026-08-01 through 2026-08-03; sessions on 2026-08-04 remain open at the 15:30:00 simulation cutoff.
- Store staffing covers shift templates spanning 05:30 to 13:00; midday relief begins at 13:00.
- All store timestamps operate strictly in the `America/Los_Angeles` time zone.
- Reconciliation variance must evaluate against `register_reconciliations` (72 network-wide rows) before closing register drawers.