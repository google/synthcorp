# Store s05 Shift Handover Reference

Operational handover state for Store s05 as of 2026-08-20 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active cashier station assignment tracked in `register_sessions`. |
| Midday Handover | Operational shift transfer aligning to `shift_templates` (05:30 morning to 13:00 midday transition). |
| Drawer Reconciliation | Cash count validation linking `cash_drawer_counts` to `register_reconciliations`. |
| Z-Report | Final end-of-day register closure report generated into `pos_s05_z_reports`. |

## Bespoke Formulas & Thresholds

- **Cash Variance** = `actual_cash_amount` − `expected_cash_amount` from `register_reconciliations`. Threshold: absolute variance > $0.00 flags manager review.
- **Store s05 Average Ticket** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets`. Benchmark: $10.74 across 1,614 tickets ($17,334.90 total gross).
- **Modifier Attach Cost** = SUM(`modifier_price`) ÷ COUNT(`ticket_item_id`) reading `pos_s05_ticket_items`. Benchmark: $4.52 average item across 3,941 line items ($17,804.75 gross).
- **Shift Coverage Ratio** = COUNT(`punch_id`) ÷ COUNT(`shift_assignment_id`) reading `time_punches` against `shift_assignments`. System benchmark: 1.00 (1,233 punches against 1,233 assignments).

## Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `OPEN` | Active register session accepting customer tenders. | No |
| `CLOSED` | Session ended; awaiting drawer count in `cash_drawer_counts`. | Yes |
| `RECONCILED` | Balanced session finalized in `register_reconciliations`. | Yes |
| `PENDING_AUDIT` | Drawer imbalance flagged; requires store manager sign-off. | Yes |

## Reporting Caveats

- Store s05 has 38 historical Z-reports logged in `pos_s05_z_reports` through 2026-08-19; 2026-08-20 midday numbers remain open until evening reconciliation.
- Tenders in `pos_s05_tenders` total 1,561 transactions ($18,376.17 gross); tender amounts exceed net ticket revenue due to split payments and card pre-authorizations.
- All 18 estate registers operate under `America/Los_Angeles`; query filters must use local timestamps to avoid cross-day misallocation across the 360 network register sessions.
- System scheduled shifts span 05:30 to 13:00; time punch records matching midday handover breaks must be cross-referenced with `break_records` (1,233 rows).