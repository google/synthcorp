# Store s03 Operational Checklist & Register Settlement Reference

Store s03 opening and closing verification baseline for 2026-08-01 through 2026-08-10: 802 POS tickets ($7,966.76 gross revenue, $9.93 average ticket), 770 tenders ($8,472.67), and 20 register Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register close record stored in `pos_s03_z_reports` (20 rows). |
| Cash Drawer Count | Physical currency tally recorded per register session in `cash_drawer_counts`. |
| Sanitation Check | Temperature and facility hygiene log captured in `sanitation_checks` (176 chain rows). |
| Settlement Reconciliation | Variance verification pairing `pos_s03_tenders` to counted drawer totals in `register_reconciliations`. |

## 2. Bespoke Formulas and Thresholds

- **Session Cash Variance** = `cash_drawer_counts.counted_amount` − `pos_s03_tenders.tender_amount`; flagged if absolute difference > $0.00 (system-wide variance across 54 audited shifts in `int_cash_variances` is -$20.00).
- **Average Ticket Value** = SUM(`pos_s03_tickets.gross_amount`) ÷ COUNT(`pos_s03_tickets.ticket_id`); s03 baseline is $7,966.76 ÷ 802 = $9.93.
- **Tender Realization Ratio** = SUM(`pos_s03_tenders.tender_amount`) ÷ SUM(`pos_s03_tickets.gross_amount`); s03 baseline is $8,472.67 ÷ $7,966.76 = 1.0635, accounting for tip pool contributions.

## 3. Status Encodings

| Stored value | Meaning | Counts in settlement |
| --- | --- | --- |
| `BALANCED` | Register tender matches physical drawer count with zero delta. | Yes |
| `DISCREPANT` | Counted cash differs from recorded tender; posts to `int_cash_variances`. | Yes |
| `CLOSED` | Session completed and verified by manager at end-of-day. | Yes |
| `OPEN` | Shift actively in progress; excluded from daily settlement rollups. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` currently contain 0 rows; checklist verification queries must read directly from `sanitation_checks` and `register_reconciliations`.
- Earliest opening shift begins at 05:30 per `shift_templates`; temperature checks and sanitation logs must precede the first ticket timestamp.
- Store s03 generated 20 Z-reports across the 10-day period (exactly 2 reports per calendar day across its active POS terminal).
- Tender transactions total $8,472.67 across 770 records, exceeding raw ticket item amounts ($8,214.25 across 1,873 items) due to modifiers and tips.