# Store s05 Opening and Closing Checklist Reference

Operational checklist standards, register settlement reconciliation, and sanitation procedures for Store s05 (`America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening Checklist | Morning tasks starting at 05:30 shift template; unlocks stations, logs ambient temps, sets drawers. |
| Z-Report | Final register terminal settlement stored in `pos_s05_z_reports` (46 reports, 2026-08-01 to 2026-08-23). |
| Register Reconciliation | End-of-day balancing record in `register_reconciliations` matching tenders to drawer totals. |
| Sanitation Check | Food safety station inspection entry in `sanitation_checks` (384 system records through 2026-08-24). |

## 2. Settlement & Verification Metrics

- **Average Ticket Value** = SUM(`pos_s05_tickets.amount`) ÷ COUNT(`pos_s05_tickets.ticket_id`). Store s05 baseline is $11.41 ($22,627.96 across 1,984 tickets).
- **Tender Realization Rate** = SUM(`pos_s05_tenders.amount`) ÷ SUM(`pos_s05_tickets.amount`). S05 captured $24,031.44 over 1,922 tenders.
- **Drawer Over/Short Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount` across 432 audit events.
- **Dial-in Wastage Cost** = SUM(`rpt_dial_in_wastage_daily.cost_amount`) evaluated during opening grinder calibrations (bounds 15.0 to 38.0).

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward completion |
| --- | --- | --- |
| `COMPLETED` | Task or check verified and signed off by shift lead. | Yes |
| `ZREL` | Drawer batch released and zero-balanced to POS terminal. | Yes |
| `PENDING` | Routine scheduled or shift in progress; open drawer. | No |
| `FLAGGED` | Temperature or count discrepancy outside par limits. | No |

## 4. Reporting Caveats

- `pos_s05_z_reports` contains 46 settlement runs covering 2026-08-01 through 2026-08-23; August 24 reconciliations remain open in `register_sessions` (438 total enterprise sessions).
- Store s05 recorded 5,118 ticket items ($23,249.20 gross); item revenue exceeds raw ticket revenue ($22,627.96) prior to discount allocations.
- Sanitation checks evaluate 1,537 systemwide temperature readings; rows flagged outside thresholds require corrective action before handover.
- All checklist timestamps evaluate against `America/Los_Angeles` local time; opening checklists post on shifts starting at 05:30.