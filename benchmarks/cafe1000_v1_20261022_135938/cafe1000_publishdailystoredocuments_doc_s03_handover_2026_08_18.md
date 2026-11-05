# Store s03 Shift Handover Reference Note

Midday operational state for store `s03` as of 2026-08-18 15:30:00 (America/Los_Angeles). Cumulative store metrics: 1,373 tickets ($14,642.20 gross, $10.66 average), 3,366 ticket items ($15,090.65 gross), 1,324 tenders ($15,564.77 gross), and 34 Z-reports spanning 2026-08-01 to 2026-08-17.

## Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Active `register_sessions` partition transferred or closed at shift change. |
| Drawer Count | Physical denomination balance recorded in `cash_drawer_counts`. |
| Midday Coverage | Operational staffing scheduled between `05:30` and `13:00` per `shift_templates`. |
| Z-Report Audit | Terminal day-end closure report captured in `pos_s03_z_reports`. |

## Metrics and Thresholds

- **Item Attach Rate** = `COUNT(pos_s03_ticket_items.item_id)` ÷ `COUNT(pos_s03_tickets.ticket_id)`. Store `s03` cumulative baseline is 2.45 items/ticket (3,366 items ÷ 1,373 tickets).
- **Tender Variance** = `SUM(pos_s03_tenders.amount)` − `SUM(pos_s03_tickets.total_amount)`. Current delta is +$922.57 ($15,564.77 tenders vs $14,642.20 tickets) attributable to tips.
- **Coverage Attainment** = Scheduled `shift_assignments` vs active `time_punches` during the 05:30–13:00 window. Values below 0.85 require escalation.
- **Drawer Discrepancy** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount` from `register_reconciliations`. Variance > $5.00 triggers immediate review.

## Status Encodings

| Stored Value | Meaning | Counts in Handover |
| --- | --- | --- |
| `OPEN` | Active terminal session accepting receipts. | Yes |
| `RECONCILED` | Closed register session matched against cash drawer. | Yes |
| `PENDING_AUDIT` | Drawer count discrepancy exceeds threshold. | No |
| `CLOSED` | Finalized register shift batch committed to Z-reporting. | Yes |

## Reporting Caveats

- `pos_s03_z_reports` contains 34 reconciled runs ending 2026-08-17; current active trading on 2026-08-18 has not posted a Z-report.
- Gross tender values ($15,564.77 across 1,324 rows) exceed ticket gross revenue ($14,642.20 across 1,373 rows) due to pooled card tips and tender splits.
- All store `s03` shift events operate under `America/Los_Angeles`; schedule templates `05:30` and `13:00` must be converted to UTC for database queries.
- Unreconciled registers active at 15:30:00 remain uncommitted in `register_reconciliations` until afternoon handover completion.