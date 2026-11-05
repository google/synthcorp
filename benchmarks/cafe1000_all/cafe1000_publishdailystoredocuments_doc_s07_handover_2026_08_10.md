# Store s07 Shift Handover Reference

## Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift transition at 15:30:00 between morning templates (05:30) and afternoon rosters. |
| Z-Report | Terminal register closeout event in `pos_s07_z_reports`; 18 records logged (2026-08-01 to 2026-08-09). |
| Cash Reconciliation | Drawer balance comparison from `cash_drawer_counts` posted to `register_reconciliations`. |
| Shift Assignment | Scheduled partner shift spanning `shift_templates` (earliest 05:30, latest 13:00 start). |

## Handover & POS Metrics

- **Register Gross Sales** = SUM(`pos_s07_tickets.amount`); Store s07 totals $7,188.98 across 744 tickets (average ticket $9.66).
- **Tender Gross Captured** = SUM(`pos_s07_tenders.amount`); Store s07 totals $7,685.04 across 719 tenders (average tender $10.69).
- **Basket Item Total** = SUM(`pos_s07_ticket_items.amount`); Store s07 totals $7,404.90 across 1,690 lines (average item $4.38).
- **Network Cash Variance** = SUM(`int_cash_variances.variance_amount`); totals $-3.00 across 36 records (average $-0.08).

## Register & Session Status Encodings

| Stored value | Meaning | Included in shift reporting |
| --- | --- | --- |
| `OPEN` | Active register session during midday trading; unclosed drawer. | Yes |
| `CLOSED` | Terminal shift closed; drawer counted in `cash_drawer_counts`. | Yes |
| `RECONCILED` | Finalized against `register_reconciliations` (180 total records). | Yes |

## Reporting Caveats

- `pos_s07_z_reports` records run through 2026-08-09; midday sessions for 2026-08-10 remain unbatched until end-of-day close.
- All shift templates and timestamps operate in the `America/Los_Angeles` time zone.
- Midday operational events for 2026-08-10 include 1 health inspection at 10:00:00 with 3 logged findings in `inspection_findings`.
- Store s07 ticket count (744) does not equal tender count (719) due to split-tender and non-tender ticket exceptions.