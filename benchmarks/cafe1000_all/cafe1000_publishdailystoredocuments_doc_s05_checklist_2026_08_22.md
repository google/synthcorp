# Store s05 Opening and Closing Checklist Reference

Operational parameters, settlement rules, and verification standards for store `s05` across the active window of 2026-08-01 through 2026-08-21 (simulation snapshot 2026-08-22 15:30:00).

## Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final end-of-day register settlement generated in `pos_s05_z_reports` (42 rows). |
| Cash Drawer Count | Physical count of currency recorded in `cash_drawer_counts` at open and close. |
| Register Reconciliation | Daily balancing record in `register_reconciliations` pairing tenders against terminal transactions. |
| Sanitation Check | Food safety and cleaning routine logged in `sanitation_checks` (352 total rows across chain). |

## Metric Formulas and Thresholds

- **Store s05 Gross Revenue** = SUM(`amount`) across `pos_s05_tickets`. Ground-truth total is $19,971.23 across 1,793 tickets (average ticket $11.14).
- **Tender Variance** = SUM(`pos_s05_tenders.amount`) − SUM(`pos_s05_tickets.amount`). Ground truth tender total is $21,195.31 across 1,735 transactions.
- **Expected Cash Variance** = `actual_amount` − `expected_amount` in `int_cash_variances`. Network benchmark volume is 252 records totaling -$18.00 (average -$0.07 per drawer).
- **Item Sales Yield** = SUM(`amount`) in `pos_s05_ticket_items`. Store s05 logged 4,522 items totaling $20,513.70 (average line $4.54).

## Status and Verification Encodings

| Stored value | Meaning | Settles / Counts |
| --- | --- | --- |
| `ZREL` | Register release / member loyalty audit state verified at daily batch. | Yes |
| `05:30` | Earliest opening shift template time in `shift_templates` for opening prep. | Yes |
| `13:00` | Latest shift template start in `shift_templates` covering closing handover. | Yes |

## Reporting Caveats

- Operating hours and shift timestamps for `s05` are bound to timezone `America/Los_Angeles`.
- Tables `store_tasks` and `store_task_completions` contain 0 rows; checklist operational reporting must query `sanitation_checks` and `register_reconciliations` directly.
- `pos_s05_z_reports` contains exactly 42 settlement reports terminating on 2026-08-21; the 2026-08-22 closing cycle is incomplete at snapshot time 15:30:00.
- Void tracking for checklist auditing relies on raw POS logs; chain-wide `int_voids_and_comps` lists 104 records with $0.00 gross value.