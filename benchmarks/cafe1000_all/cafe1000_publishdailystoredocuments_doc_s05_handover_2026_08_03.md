# Store s05 Shift Handover Note

Operational status through 2026-08-03 15:30:00 (America/Los_Angeles) covering register sessions, staffing coverage, and midday operations for store s05.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Single cash drawer operational window in `register_sessions` tied to a POS terminal config. |
| Z-Report | Final end-of-day register reconciliation record stored in `pos_s05_z_reports` / `pos_z_reports`. |
| Midday Handover | Operational transition window between morning (05:30) and afternoon shifts (ending by 15:30). |
| Tender Summary | Settled payments recorded across counter transactions in `pos_s05_tenders`. |

## Key Metrics & Formulas

- **Store s05 POS Ticket Revenue** = `SUM(total_amount)` from `pos_s05_tickets`: 172 tickets totaling $1,532.39 (average ticket $8.91).
- **Store s05 Item Sales** = `SUM(extended_price)` from `pos_s05_ticket_items`: 372 items totaling $1,581.00 (average line $4.25).
- **Tendered Revenue Settlement** = `SUM(amount)` from `pos_s05_tenders`: 161 tenders totaling $1,587.40 (average tender $9.86).
- **Z-Report Reconciliation Variance** = Difference between `pos_s05_z_reports` total ($1,532.39 across 4 reports, average $424.30) and actual cash drawer counts in `cash_drawer_counts`.
- **Midday Shift Coverage** = Shift assignments from `shift_assignments` matching template range 05:30 to 13:00; verified against `time_punches` and `break_records`.

## Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active register session or ongoing drawer count. | No |
| `CLOSED` | Completed register session, reconciled with `pos_s05_z_reports`. | Yes |
| `Z_CLOSED` | Session closed with formal Z-report generation (4 reports logged). | Yes |
| `VOID` | Voided line item or order in `receipt_voids` (46 chain-wide records). | No |

## Reporting Caveats

- Closed Z-reports in `pos_s05_z_reports` cover historical operational dates 2026-08-01 through 2026-08-02; 2026-08-03 midday registers remain active in `register_sessions` until end-of-day closing.
- Tender count (161 tenders, $1,587.40) differs from ticket count (172 tickets, $1,532.39) due to split payments and promotions.
- Store s05 operates under `America/Los_Angeles` timezone; audit queries must avoid UTC conversion shifts when aggregating midday metrics.
- Refunds for store s05 register sessions show 0 records in `refunds`; reversals are tracked as voids or goodwill credits.