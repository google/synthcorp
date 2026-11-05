# Store s04 Shift Handover Reference Note

Operational handover reference for Store s04 covering register sessions, staffing coverage, and midday operational metrics as of 2026-08-17 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` lifecycle row tracking terminal open/close state and opening float. |
| Z-Report | Final end-of-shift register settlement exported to `pos_s04_z_reports` / `pos_z_reports`. |
| Midday Window | Operational interval between morning opening (05:30 template) and afternoon shift relief. |
| Cash Reconciliation | Audit matching `cash_drawer_counts` against expected drawer totals in `register_reconciliations`. |

## 2. Bespoke Metrics & Thresholds

- **Ticket Average** = SUM(`pos_s04_tickets.gross_amount`) ÷ COUNT(`pos_s04_tickets.id`). Ground truth Store s04 ticket average is $10.68 across 1,356 tickets ($14,487.31 total).
- **Modifier Attach Rate** = COUNT(`receipt_line_modifiers.id`) ÷ COUNT(`receipt_lines.id`). Store base records 31,502 total receipt lines with 23,474 applied modifiers.
- **Tender Mix Average** = SUM(`pos_s04_tenders.amount`) ÷ COUNT(`pos_s04_tenders.id`). Store s04 generated $15,317.81 across 1,292 tender records, averaging $11.86.
- **Shift Comp Ratio** = Total midday promo comps ÷ gross receipts. Ground truth daily Comp Ratio runs across 72 tracking summaries in `rpt_shift_comp_ratio_daily`.

## 3. Status Encodings & Register State

| Stored Value | Meaning | Counts for Shift Audit |
| --- | --- | --- |
| `OPEN` | Active register session accepting sales | Yes |
| `CLOSED` | Shift ended; drawer pulled and balanced | Yes |
| `RECONCILED` | `register_reconciliations` complete with drawer count verified | Yes |
| `ZREL` | Zero-relevance / administrative audit tag | No |

## 4. Reporting Caveats

- Store s04 local tables (`pos_s04_tickets`, `pos_s04_ticket_items`, `pos_s04_tenders`, `pos_s04_z_reports`) cover 2026-08-01 through 2026-08-16; real-time midday transactions on 2026-08-17 reside in staging and raw tables.
- Network and POS synchronization errors (`pos_sync_errors` count: 8) require querying `int_receipts_unified` rather than single-register exports for enterprise reconciliations.
- Drawer variance in `int_cash_variances` records a cumulative -$15.00 across all 162 enterprise variance events; query discrepancies at shift handover before running Z-reports.