# Store s06 Shift Handover Reference

Operational state for store s06 as of 2026-08-08 15:30:00 (America/Los_Angeles). Historical baseline covers 2026-08-01 through 2026-08-07 with 548 tickets and 14 completed Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active terminal operating window logged in `register_sessions`. |
| Z-Report | Final end-of-day register closure report stored in `pos_s06_z_reports`. |
| Drawer Count | Physical cash verification logged in `cash_drawer_counts` and balanced in `register_reconciliations`. |
| Shift Assignment | Scheduled partner window matching templates (05:30 to 13:00) against `time_punches`. |

## 2. Metrics

- **Average Ticket** = `pos_s06_tickets.total_amount` ÷ COUNT(`pos_s06_tickets`). Store s06 baseline is $9.01 across 548 tickets ($4,936.15 gross).
- **Item Attach Rate** = COUNT(`pos_s06_ticket_items`) ÷ COUNT(`pos_s06_tickets`). Baseline is 2.15 (1,178 items totaling $5,096.00 across 548 tickets).
- **Tender Collection Yield** = SUM(`pos_s06_tenders.amount`) ÷ SUM(`pos_s06_tickets.total_amount`). Baseline yields $5,247.74 across 528 tender records.
- **Cash Variance Alert** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`; discrepancies > $5.00 require audit logging in `register_reconciliations`.

## 3. Status encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active register session or shift currently processing tickets. | Yes |
| `CLOSED` | Completed session pending reconciliation and Z-report generation. | Yes |
| `ZREL` | Reconciled session formally released and posted to daily summaries. | Yes |
| `VOID` | Cancelled terminal session or aborted transaction. | No |

## 4. Reporting caveats

- At 2026-08-08 15:30:00, midday shift reconciliation for 2026-08-08 is in progress; `pos_s06_z_reports` contains only 14 closed records through 2026-08-07.
- Gross tender value ($5,247.74) exceeds ticket sales ($4,936.15) due to tip allocations recorded directly within `pos_s06_tenders`.
- Shift timestamps in `time_punches` require conversion to `America/Los_Angeles` before evaluating compliance against scheduled templates (05:30 opening).
- Midday register swaps do not post to `daily_sales_summary` until full session closure and drawer reconciliation occur.