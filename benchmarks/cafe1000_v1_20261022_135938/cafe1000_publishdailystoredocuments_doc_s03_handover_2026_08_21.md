# Store s03 Shift Handover Reference

Operational state for Store s03 through simulation timestamp 2026-08-21 15:30:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Continuous drawer open-to-close period logged in `register_sessions`. |
| Midday Handover | Operational shift change occurring between the 05:30 opening shift and the 13:00 afternoon template. |
| Z-Report | Final end-of-day register reconciliation record stored in `pos_s03_z_reports`. |
| Cash Variance | Difference between counted tender in `cash_drawer_counts` and system calculated totals in `register_reconciliations`. |

## 2. Handover Metrics and Formulas

- **Average Store Ticket** = `pos_s03_tickets.gross_amount` ÷ row count. Ground truth stands at $10.91 across 1,634 tickets ($17,823.30 total).
- **Line Item Average** = `pos_s03_ticket_items.amount` ÷ row count. Fixed at $4.50 across 4,075 items ($18,334.65 total).
- **Average Tender Settlement** = `pos_s03_tenders.amount` ÷ row count. Averages $12.02 across 1,573 tender events ($18,907.19 total).
- **Drawer Balancing Threshold** = Absolute variance between `cash_drawer_counts` and expected tender exceeding $0.00 triggers discrepancy audit.

## 3. Status Encodings

| Stored value | Meaning | Counts in Shift Summary |
| --- | --- | --- |
| `OPEN` | Active register session currently accepting customer transactions. | Yes |
| `CLOSED` | Balanced and closed drawer session mapped to a completed Z-report. | Yes |
| `RECONCILED` | Register drawer verified with zero variance against payment ledger. | Yes |
| `VOIDED` | Cancelled order line before tender completion. | No |

## 4. Reporting Caveats

- `pos_s03_z_reports` contains exactly 40 closed drawer reports between 2026-08-01 and 2026-08-20; 2026-08-21 midday sessions remain open prior to nightly close.
- Staff coverage reflects templates starting between 05:30 and 13:00 across 112 system employees and 6 standard job roles.
- Gross tender totals ($18,907.19 across 1,573 records) exceed ticket sales totals ($17,823.30) due to tips and tax reconciliation.
- Cash drawer balances must reconcile against both `cash_drawer_counts` (378 enterprise rows) and `register_reconciliations` (378 enterprise rows).