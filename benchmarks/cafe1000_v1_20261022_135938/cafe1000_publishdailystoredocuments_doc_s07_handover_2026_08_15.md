# Store s07 Shift Handover Reference

Operational status for Store s07 at simulation timestamp 2026-08-15 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Staffing transition between the opening shift (template 05:30) and afternoon shift at 13:00. |
| Register Session | Active POS terminal assignment tracked in `register_sessions` and balanced via `cash_drawer_counts`. |
| Z-Report | Final end-of-day register balancing report; 28 reports recorded in `pos_s07_z_reports`. |
| Tender Split | Multi-tender transaction logged across `pos_s07_tenders` relative to ticket line items. |

## 2. Metrics

- **Average Ticket Amount** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets`. Store s07 standard ran at $10.50 across 1,189 tickets ($12,480.40 gross revenue).
- **Basket Line Density** = COUNT(`item_id`) ÷ COUNT(`ticket_id`) from `pos_s07_ticket_items` and `pos_s07_tickets`. Store s07 achieved 2.41 items/ticket (2,868 items totaling $12,856.75).
- **Tender Variance Ratio** = SUM(`amount`) from `pos_s07_tenders` ÷ SUM(`gross_amount`) from `pos_s07_tickets`. Handover ratio is 1.066 ($13,304.42 tendered across 1,148 transactions vs $12,480.40 ticket gross).
- **Drawer Variance** = `actual_cash_amount` − `expected_cash_amount` evaluated in `register_reconciliations`.

## 3. Status Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `OPEN` | Terminal drawer actively taking orders during morning or midday shift. | Yes |
| `CLOSED` | Shift ended; register locked pending drawer count. | Yes |
| `RECONCILED` | Terminal balanced against `pos_s07_z_reports` and cash drops. | Yes |
| `VOID` | Cancelled order line logged in `receipt_voids` (225 total system records). | No |

## 4. Reporting Caveats

- POS store extracts cover completed trading from 2026-08-01 through 2026-08-14; midday drawer counts for 2026-08-15 15:30:00 remain unclosed.
- `pos_s07_z_reports` reflects 28 closed reports over 14 operational dates, representing exactly 2 terminal reconciliations per operational day.
- Tender count in `pos_s07_tenders` (1,148 rows, $13,304.42) differs from ticket volume (1,189 rows) due to card tip adjustments and split tenders.
- Shift schedules map to `shift_templates` starting at 05:30 with turnover at 13:00 under the America/Los_Angeles timezone.