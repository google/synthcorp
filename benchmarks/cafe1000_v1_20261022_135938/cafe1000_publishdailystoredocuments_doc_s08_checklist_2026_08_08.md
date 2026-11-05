# Store s08 Opening and Closing Checklist Reference

Operational checklist rules covering daily opening tasks, register settlement verification, and sanitation routines for Store s08.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active drawer period tracked in `register_sessions`; requires open and close counts in `cash_drawer_counts`. |
| Z-Report | Final end-of-day register reconciliation report logged in `pos_s08_z_reports` (14 records, 2026-08-01 to 2026-08-07). |
| Sanitation Check | Food safety and disinfection routine recorded in `sanitation_checks` (128 company-wide records). |
| Opening Float | Base opening cash drawer counted and verified before the earliest 05:30 shift start. |

## 2. Bespoke Metrics & Thresholds

- **Drawer Variance** = `actual_amount` − `expected_amount` from `cash_drawer_counts`. Hard escalation threshold is variance > ±$5.00 per session.
- **Tender-to-Net Ratio** = SUM(`pos_s08_tenders.amount`) ÷ SUM(`pos_s08_tickets.total_amount`). Store s08 benchmark is 1.062 ($6,040.56 across 605 tenders vs $5,687.95 across 627 tickets) due to tip allocations and tender surcharges.
- **Item Average Gross** = SUM(`amount`) ÷ COUNT(`item_id`) from `pos_s08_ticket_items`. Benchmark is $4.31 across 1,363 items totaling $5,868.50.
- **Daily Station Reconciliation Count** = Exactly 2 completed `register_reconciliations` rows per day for Store s08 (14 total completed across the 7-day reporting period).

## 3. Status Encodings

| Stored Value | Meaning | Verified for Settlement |
| --- | --- | --- |
| `OPEN` | Shift active; opening checklist verified, drawer unlocked. | No |
| `BALANCED` | Register count matches expected session totals within ±$5.00. | Yes |
| `DISCREPANT` | Register count exceeds ±$5.00 threshold; requires manager review. | Yes |
| `COMPLETED` | Sanitation check or cleaning routine executed and logged. | Yes |

## 4. Reporting Caveats

- `pos_s08_z_reports` contains 14 rows ending 2026-08-07; midday checklists for 2026-08-08 remain unclosed as of simulation timestamp 15:30:00.
- Shift templates start at 05:30; any opening checklist timestamped before 05:30 posts to the previous calendar day's late closing window.
- Table `store_task_completions` contains 0 rows; task audit compliance must be queried directly from `sanitation_checks` and `register_reconciliations`.
- Tender settlement records in `pos_s08_tenders` (605 transactions) do not equal raw ticket count (627) because split tender payments map multiple tenders to single receipts.