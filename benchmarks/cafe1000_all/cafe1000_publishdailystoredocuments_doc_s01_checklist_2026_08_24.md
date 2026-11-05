# Store s01 Opening and Closing Checklist Reference

Operational rules for Store s01 opening readiness, register settlement verification, and sanitation routines.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Mandatory pre-trade verification completed before the 05:30 shift template start. |
| Z-Report | Final end-of-day register settlement record stored in `pos_s01_z_reports`. |
| Drawer Count | Opening float and closing physical currency count logged in `cash_drawer_counts`. |
| Sanitation Check | Scheduled hygiene and equipment inspection recorded in `sanitation_checks`. |

## 2. Settlement & Verification Metrics

- **Drawer Cash Variance** = `actual_amount` − `expected_amount` from `cash_drawer_counts`. Variance threshold is $0.00; system recorded network-level gross variance of -$37.00 across 288 records.
- **Store s01 Ticket Average** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`pos_s01_tickets.ticket_id`). Benchmark is $11.36 ($33,944.89 total over 2,989 tickets).
- **Tender-to-Item Surcharge Margin** = SUM(`pos_s01_tenders.amount`) − SUM(`pos_s01_ticket_items.amount`). Baseline difference is $1,244.59 ($36,179.34 tenders vs $34,934.75 items).
- **Sanitation Compliance Ratio** = COUNT(`sanitation_checks.check_id`) WHERE `status = 'PASSED'` ÷ COUNT(`sanitation_checks.check_id`). Target is 1.00 daily.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `OPEN` | Active register session in `register_sessions`. | No |
| `CLOSED` | Shift ended, drawer count submitted. | Yes |
| `RECONCILED` | Register balanced in `register_reconciliations`. | Yes |
| `PASSED` | Sanitation check cleared in `sanitation_checks`. | No |

## 4. Reporting Caveats

- `pos_s01_z_reports` contains 69 records across 3 registers for 2026-08-01 through 2026-08-23; closing batches for 2026-08-24 post after the 15:30:00 simulation cutoff.
- `pos_s01_tenders` (2,900 rows, $36,179.34) does not match `pos_s01_tickets` count (2,989 rows, $33,944.89) due to split tenders and gratuity inclusions.
- Shift assignments begin at 05:30; checklist logs timestamped before 05:30 link to the prior operating date.
- Store task routines populate `sanitation_checks` (384 network rows) and `register_reconciliations` (432 rows), while `store_tasks` and `store_task_completions` remain unpopulated (0 rows).