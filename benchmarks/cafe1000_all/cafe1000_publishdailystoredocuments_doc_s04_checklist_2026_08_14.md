# Store s04 Opening and Closing Checklist Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | POS closeout settlement record stored in `pos_s04_z_reports` (26 rows, 2026-08-01 to 2026-08-13). |
| Cash Drawer Reconciliation | End-of-shift drawer count verified in `register_reconciliations` (252 system rows). |
| Grinder Calibration | Dial-in grind size and extraction logged in `grinder_calibrations` (range 16.0 to 38.0). |
| Sanitation Check | Food safety routines tracked in `sanitation_checks` (224 rows, 2026-08-01 to 2026-08-14). |

## Metrics & Thresholds

- **Cash Drawer Variance** = `counted_amount` − `expected_amount` in `register_reconciliations`; network variance in `int_cash_variances` totals -$16.00 across 108 records (average -$0.15).
- **Store s04 Ticket Total** = SUM(`total_amount`) in `pos_s04_tickets`; Store s04 logged $11,626.75 across 1,114 tickets (average ticket $10.44).
- **POS Tender Settlement** = SUM(`amount`) in `pos_s04_tenders`; Store s04 reconciled $12,277.93 across 1,059 tender transactions.
- **Item Sales Settlement** = SUM(`item_total`) in `pos_s04_ticket_items`; Store s04 logged $11,967.25 across 2,684 ticket items (average $4.46).

## Encodings & Operational Parameters

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `05:30` | Earliest opening shift template time in `shift_templates`. | Yes |
| `13:00` | Latest shift template start time in `shift_templates`. | Yes |
| `America/Los_Angeles` | Store operational timezone in `stores` and `dim_store`. | Yes |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; checklist verification queries must evaluate `pos_s04_z_reports`, `sanitation_checks`, and `register_reconciliations` directly.
- Store s04 Z-reports span 2026-08-01 through 2026-08-13 (26 records); the simulation timestamp ends mid-day at 2026-08-14 15:30:00 prior to closing checklist completion.
- Water filter replacement routines occur only on 2026-08-07 (16 rows across network); opening checklists do not log daily filter swaps.
- System-wide POS synchronization errors are isolated in `pos_sync_errors` (7 rows); network register sessions count 252 total.