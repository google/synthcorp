# Store s08 Shift Handover Reference Note

Store s08 midday handover state at 2026-08-27 15:30:00 (timezone `America/Los_Angeles`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or closed drawer lifecycle record in `register_sessions`. |
| Z-Report | Final end-of-day register reconciliation record stored in `pos_s08_z_reports` / `pos_z_reports`. |
| Tender Audit | Reconciled tender record linking drawer tenders to settle batches in `pos_s08_tenders`. |
| Midday Handover | Midday count and coverage transfer between shift templates (05:30 open vs 13:00 midday). |

## 2. Bespoke Metric Formulas & Thresholds

- **Midday Register Sales** = SUM(`total_amount`) from `pos_s08_tickets` (Store s08 totals 2,273 tickets, $25,821.12 gross revenue, average ticket $11.36).
- **Tender Reconciled Ratio** = SUM(`amount`) from `pos_s08_tenders` ÷ SUM(`total_amount`) from `pos_s08_tickets` ($27,526.70 across 2,197 tenders vs $25,821.12 across 2,273 tickets).
- **Modifier Attach Rate** = COUNT(`pos_s08_ticket_items`) with modifiers ÷ COUNT(`pos_s08_ticket_items`) (Store s08 has 5,872 items totaling $26,583.10; system-wide `receipt_line_modifiers` average ticket $0.72).
- **Cash Drawer Variance** = `actual_cash` − `expected_cash` from `cash_drawer_counts`; flagged when absolute variance > $0.00 (`int_cash_variances` records net -$37.00 across 342 records).

## 3. Register & Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `COMPLETED` | Ticket finalized and payment processed | Yes |
| `VOID` | Cancelled transaction; tracked in `receipt_voids` (400 total) | No |
| `REFUND` | Settled return; tracked in `refunds` (48 total, $352.00) | No |
| `ZREL` | Released member state verified in daily audit views | Yes |

## 4. Reporting Caveats

- Store s08 has 52 historical Z-reports in `pos_s08_z_reports` covering 2026-08-01 through 2026-08-26; today's 2026-08-27 mid-shift sessions remain unfinalized.
- Shift scheduling maps to `shift_templates` spanning 05:30 to 13:00 across 1,634 system-wide `shift_assignments` and `time_punches`.
- POS sync health shows 11 historical system errors in `pos_sync_errors`; check staging batches if terminal counts mismatch physical tallies.
- Daily food safety logs for 2026-08-27 confirm 2 completed records in `view_food_safety_log_summary_2026_08_27`.