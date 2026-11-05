# Store s01 Shift Handover Reference

Operational state at 2026-08-09 15:30:00 for store s01: 1,069 tickets ($10,231.91), 2,413 ticket items ($10,532.35), 1,036 tender entries ($10,910.60), and 24 Z-reports logged across 2026-08-01 to 2026-08-08.

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or completed terminal work shift recorded in `register_sessions`. |
| Midday Handover | Operational exchange at 15:30:00 bridging opening templates (`05:30`) to evening close. |
| Drawer Variance | Net deviation between counted cash and expected cash recorded in `register_reconciliations`. |
| Dial-in Offset | Daily equipment adjustment recorded in `grinder_calibrations` (tolerance 17.0 to 38.0). |

## Shift Metrics & Formulas

- **Ticket Item Density** = COUNT(`pos_s01_ticket_items.ticket_item_id`) ÷ COUNT(`pos_s01_tickets.ticket_id`). Store s01 historical baseline is 2.26 items/ticket ($4.36 average item amount).
- **Average Tender Amount** = SUM(`pos_s01_tenders.amount`) ÷ COUNT(`pos_s01_tenders.tender_id`). Store s01 benchmark is $10.53 across 1,036 completed payment transactions.
- **Cash Drawer Imbalance** = `cash_drawer_counts.counted_amount` − `cash_drawer_counts.expected_amount`. System-wide variance across 18 audited records totals $-1.00.
- **Grinder Calibration Setting** = `grinder_calibrations.setting_value`. Operational window requires values within 17.0 to 38.0.

## Encodings

| Stored value | Meaning | Counts toward shift total |
| --- | --- | --- |
| `OPEN` | Unclosed register session in `register_sessions`. | Yes (WIP) |
| `CLOSED` | Balanced register session pending manager sign-off. | Yes |
| `RECONCILED` | Reconciled session matching `register_reconciliations`. | Yes |
| `SYNC_ERROR` | Terminal failure logged in `pos_sync_errors` (3 total instances). | No |

## Reporting Caveats

- `pos_s01_z_reports` ends on 2026-08-08 (24 reports); midday handover on 2026-08-09 at 15:30:00 reflects open drawer state prior to end-of-day Z-closeout.
- Shift assignments span 545 scheduled blocks (`shift_assignments`); attendance reconciliation must pair `time_punches` (545 rows) against template hours `05:30`–`13:00`.
- 3 unmapped terminal errors exist in `pos_sync_errors`; un-synced orders require validation before closing register sessions.
- Drawer reconciliations across all 162 enterprise `cash_drawer_counts` sessions require physical sign-off before committing to `register_reconciliations`.