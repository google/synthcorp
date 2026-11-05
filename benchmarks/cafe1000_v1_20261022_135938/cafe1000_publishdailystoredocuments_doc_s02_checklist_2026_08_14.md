# Store s02 Opening and Closing Operational Reference

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | End-of-day register closing audit stored in `pos_s02_z_reports` (39 runs across 2026-08-01 to 2026-08-13). |
| Drawer Count | Physical currency tally recorded in `cash_drawer_counts` at shift open (05:30) and close. |
| Sanitation Check | Food-contact inspection logged in `sanitation_checks` (224 operational entries company-wide). |
| Cash Variance | Discrepancy between register expected balance and physical tender in `int_cash_variances`. |

## Settlement & Verification Metrics

- **Register Settlement Balance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.total_amount`); for store s02, tender total is $17,370.09 across 1,566 records against $16,443.08 ticket volume across 1,635 records.
- **Drawer Discrepancy** = `actual_amount` − `expected_amount` read from `register_reconciliations`; network variances track to `int_cash_variances` (108 records, gross -$16.00, average ticket -$0.15).
- **Line Settlement Unit Value** = SUM(`amount`) ÷ COUNT(`ticket_item_id`) from `pos_s02_ticket_items`; store s02 baseline is $4.47 across 3,800 line items ($16,969.75 total).
- **Opening Checklist Tolerance** = `opening_float` − 200.00 from `cash_drawer_counts`; must equal $0.00 prior to active trading.

## Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `CLOSED` | Terminal settlement finished; finalized via `pos_s02_z_reports`. | Yes |
| `RECONCILED` | Balanced drawer count matching register reconciliation totals. | Yes |
| `VARIANCE` | Unbalanced closing count posted to `int_cash_variances`. | Yes |
| `OPEN` | Active register session under shift template window (05:30 to 13:00). | No |

## Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task auditing must read directly from `sanitation_checks` and `pos_s02_z_reports`.
- Store s02 reports cover 2026-08-01 through 2026-08-13; records for 2026-08-14 are incomplete as of 15:30:00 simulation time.
- All store timestamp logic operates in `America/Los_Angeles` across all 20 store locations.
- `pos_s02_tenders` (1,566 rows) does not match `pos_s02_tickets` (1,635 rows) 1:1 due to split or non-tendered receipt voids.