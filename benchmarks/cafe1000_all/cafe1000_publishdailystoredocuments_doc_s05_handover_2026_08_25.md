# Store s05 Shift Handover Reference Note

Operational snapshot as of 2026-08-25 15:30:00 America/Los_Angeles for store s05. Historical baseline encompasses 2,064 tickets ($23,684.02 gross revenue) and 48 register Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift transition occurring at 15:30:00 between opening and closing crews. |
| Register Session | Terminal operating interval in `register_sessions` paired with `cash_drawer_counts`. |
| Z-Report | Final end-of-day register balancing record stored in `pos_s05_z_reports`. |
| Tender Split | Ticket payment settled across multiple payment methods in `pos_s05_tenders`. |

## 2. Bespoke Metric Formulas & Thresholds

- **Average Ticket Value** = SUM(`pos_s05_tickets.amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Store target is $11.47 (current: $23,684.02 across 2,064 tickets).
- **Basket Line Ratio** = COUNT(`pos_s05_ticket_items.item_id`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Expected threshold is 2.59 items/ticket (5,349 items across 2,064 tickets).
- **Tender Realization Rate** = SUM(`pos_s05_tenders.amount`) ÷ SUM(`pos_s05_tickets.amount`). Standard baseline is 1.061 ($25,132.34 tendered across 1,998 transactions).
- **Drawer Reconciliation Variance** = `counted_amount` - `expected_amount` in `cash_drawer_counts`. Variance threshold is $0.00; flagged when non-zero across 450 reconciliations.

## 3. Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `OPEN` | Active register session currently processing live customer orders. | Yes |
| `CLOSED` | Completed register shift pending cash drawer reconciliation. | Yes |
| `RECONCILED` | Terminal balanced against physical cash count and Z-report. | Yes |
| `ZREL` | Loyalty status tier validated for member zero-balance release logic. | No |
| `SYNC_ERROR` | POS export failure logged in `pos_sync_errors` (11 recorded). | No |

## 4. Reporting Caveats

- Operating metrics for 2026-08-25 are intraday and incomplete past the 15:30:00 simulation cutoff.
- `pos_s05_z_reports` contains 48 completed records spanning 2026-08-01 through 2026-08-24; 2026-08-25 Z-reports generate only at end-of-day closing.
- Early shift templates execute 05:30 to 13:00; midday hours (13:00–15:30) require joining `shift_assignments` to `time_punches` to verify staffing coverage.
- POS sync failures (`pos_sync_errors` count: 11) delay ingestion from raw registers into `int_receipts_unified`.