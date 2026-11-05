# Store s06 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Operational shift change evaluated at 2026-08-18 15:30:00 covering morning templates (05:30 to 13:00). |
| Register Session | Active POS drawer assignment tracked in `register_sessions` and audited in `register_reconciliations`. |
| Z-Report | Terminal end-of-day reconciliation export stored in `pos_s06_z_reports` (34 historical store records). |

## Bespoke Metric Formulas & Thresholds

- **Tender Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.total_amount`). Baseline store s06 tender volume is $16,342.74 (1,386 tenders) against ticket revenue of $15,393.13 (1,436 tickets).
- **Drawer Reconciliation Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Absolute differences > $5.00 trigger discrepancy review across the 324 system audit counts.
- **Staffing Coverage Ratio** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`). Ratio target is 1.00; verified against 1,107 scheduled assignments and 1,107 time punches.
- **Items Per Ticket** = COUNT(`pos_s06_ticket_items.ticket_item_id`) ÷ COUNT(`pos_s06_tickets.ticket_id`). Store s06 rate is 2.45 items/ticket (3,512 items across 1,436 tickets, grossing $15,848.55).

## Session & Shift Status Encodings

| Stored value | Meaning | Counts toward active labor |
| --- | --- | --- |
| `OPEN` | Active drawer session in `register_sessions` awaiting shift-end cash count. | Yes |
| `RECONCILED` | Balanced terminal drawer finalized in `register_reconciliations`. | No |
| `ON_BREAK` | Active rest interval logged in `break_records` (1,107 system events). | No |
| `PUNCHED` | Active shift attendance confirmed in `time_punches`. | Yes |

## Reporting Caveats

- POS archive tables `pos_s06_tickets` and `pos_s06_tenders` span 2026-08-01 through 2026-08-17; current 2026-08-18 midday tickets reside in local terminal cache prior to daily Z-report close.
- Exactly 34 records exist in `pos_s06_z_reports`, representing 2 balanced register closings per operational day over the 17 completed dates.
- All store scheduling and clock intervals are anchored to timezone America/Los_Angeles with shift starts spanning 05:30 through 13:00.
- Daily food safety audit for 2026-08-18 contains 1 completed check in `view_food_safety_log_summary_2026_08_18`.