# Store s02 Opening and Closing Operational Reference

Operational reference for Store s02 procedures spanning 2026-08-01 to 2026-08-09 in timezone `America/Los_Angeles`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Dial-In Setting | Grinder setting logged in `grinder_calibrations`; ranges from 17.0 to 38.0 prior to opening shift start (earliest template `05:30`). |
| Register Session | Active terminal duration tracked in `register_sessions` (162 chain rows) paired with `cash_drawer_counts`. |
| Z-Report | Final end-of-day register settlement balancing record; Store s02 generated 24 records in `pos_s02_z_reports`. |
| Sanitation Check | Routine cleanliness verification recorded in `sanitation_checks` (144 total records, 2026-08-01 to 2026-08-09). |

## 2. Metrics

- **Drawer Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Captured in `int_cash_variances` (18 records, total $-1.00, average $-0.06).
- **Average Ticket Size** = SUM(`pos_s02_tickets.total_amount`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Store s02 baseline is $9.24 across 1,006 tickets ($9,293.41 total).
- **Basket Item Density** = COUNT(`pos_s02_ticket_items.ticket_item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Store s02 baseline is 2.20 items/ticket (2,209 items, $9,596.35 total).
- **Grinder Calibration Range** = Target parameter strictly bounded by 17.0 minimum and 38.0 maximum from `grinder_calibrations` (146 readings).

## 3. Status Encodings

| Stored value | Meaning | Counts toward settlement |
| --- | --- | --- |
| `pos_s02_z_reports` | Verified end-of-day register settlement (24 rows, 2026-08-01 to 2026-08-08). | Yes |
| `pos_s02_tenders` | Completed payment tenders (962 rows, $9,827.97 total). | Yes |
| `pos_s02_tickets` | Closed sales tickets (1,006 rows, $9,293.41 total). | Yes |
| `receipt_voids` | Cancelled lines or aborted sales (136 total system rows). | No |

## 4. Reporting Caveats

- `pos_s02_z_reports` covers 2026-08-01 through 2026-08-08; transactions on 2026-08-09 precede final daily closing settlement.
- `store_tasks` and `store_task_completions` contain 0 rows; task compliance must be verified via `sanitation_checks` (144 rows) and `temperature_readings` (576 rows).
- Total tender gross ($9,827.97 across 962 rows) exceeds ticket gross ($9,293.41 across 1,006 rows) due to tip allocations and tender reconciliation differentials.
- Opening shift template starts at `05:30`; all operational timestamps sit in `America/Los_Angeles`.