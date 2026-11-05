# Store s08 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Handover Session | A single `register_sessions` record closed during midday transition before afternoon trade. |
| Z-Report | Shift register settlement report stored in `pos_s08_z_reports` (38 rows through 2026-08-19). |
| Cash Variance | Discrepancy between drawer tally in `cash_drawer_counts` and system total in `register_reconciliations`. |
| Coverage Shift | Partner labor allocation from `shift_assignments` tied to `shift_templates` (05:30 opening, 13:00 midday). |

## Handover & Coverage Metrics

- **Average Ticket Value** = SUM(`pos_s08_tickets.gross_amount`) ÷ COUNT(`pos_s08_tickets.ticket_id`); s08 baseline is $10.64 ($18,288.42 across 1,719 tickets).
- **Items Per Ticket** = COUNT(`pos_s08_ticket_items.item_id`) ÷ COUNT(`pos_s08_tickets.ticket_id`); s08 benchmark is 2.44 items (4,187 items across 1,719 tickets totaling $18,842.50).
- **Tender Realization Rate** = SUM(`pos_s08_tenders.amount`) ÷ SUM(`pos_s08_tickets.gross_amount`); s08 actual is 1.066 ($19,496.24 across 1,662 tenders vs. $18,288.42 ticket gross).
- **Punch Coverage Compliance** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); network parity requires 1.00 (1,233 punches against 1,233 assignments).

## Session & Reconciliation Encodings

| Stored Value | Meaning | Counts Toward Shift Settlement |
| --- | --- | --- |
| `CLOSED` | Balanced session finalized in `register_sessions` (360 chain rows). | Yes |
| `OPEN` | Active unclosed register session during midday operations. | No |
| `SYNC_ERROR` | Terminal ledger push failure recorded in `pos_sync_errors` (9 network rows). | No |
| `RECONCILED` | Verified drawer balance completed in `register_reconciliations` (360 chain rows). | Yes |

## Reporting Caveats

- `pos_s08_z_reports` covers 2026-08-01 through 2026-08-19 (38 reports); midday 2026-08-20 metrics remain in open sessions at the 15:30:00 simulation cutoff.
- Tender records in `pos_s08_tenders` ($19,496.24) exceed ticket gross revenue ($18,288.42) due to captured gratuities and tip pool splits (`tip_pools` gross $26,583.54).
- Scheduled shifts operate strictly under `shift_templates` starting at 05:30 and 13:00; break records must match 1:1 with punches (1,233 `break_records`).
- Any unmapped terminal error in `pos_sync_errors` must be resolved before afternoon close to prevent offline ticket buffering.