# Store s02 Shift Handover Reference

Midday operational state for Store s02 as of 2026-08-11 15:30:00 (America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | One `register_sessions` drawer lifecycle, tied to `cash_drawer_counts` and `register_reconciliations`. |
| Midday Handover | Transition boundary between morning (05:30) and afternoon (13:00) `shift_templates`. |
| Tender Total | Net collected funds across all payment types in `pos_s02_tenders`. |
| Z-Report | Final daily closing settlement register summary recorded in `pos_s02_z_reports`. |

## Bespoke Metrics & Thresholds

- **Average Ticket Amount** = `gross_amount` ÷ `ticket_count` from `pos_s02_tickets` (lifetime benchmark: $9.63 across 1,263 tickets; $12,168.30 total gross).
- **Basket Size Attach** = COUNT(`pos_s02_ticket_items`) ÷ COUNT(`pos_s02_tickets`) (benchmark: 2.26 items/ticket from 2,853 line items).
- **Tender Variance** = SUM(`pos_s02_tenders.amount`) − SUM(`pos_s02_tickets.amount`) (historical totals: $12,868.25 tenders across 1,210 rows vs. $12,168.30 ticket sales).
- **Cash Discrepancy Flag** = `int_cash_variances.amount` < $0.00 (triggers manager audit; network total -$20.00 across 54 tracked events).

## Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `OPEN` | Active midday session accepting tenders. | Yes |
| `RECONCILED` | Completed session matched with `cash_drawer_counts`. | Yes |
| `CLOSED` | Shift ended, drawer count entered, awaiting settlement. | Yes |
| `SYNC_ERROR` | Terminal communication failure (`pos_sync_errors` = 3 logged). | No |

## Reporting Caveats

- Operating window for `pos_s02_z_reports` covers 2026-08-01 through 2026-08-10 (30 reports); 2026-08-11 midday drawers remain unreconciled until end of day.
- Shift staffing relies on 9 `shift_templates` (05:30 start to 13:00 handoff); all 663 historical `time_punches` align 1:1 with `shift_assignments`.
- Store s02 point-of-sale registers exclude direct delivery platform reconciliations (`ext_dd_reconciliation_20260805`, `ext_ue_reconciliation_20260805`).
- All register timestamps and time clocks strictly evaluate within `America/Los_Angeles` local time.