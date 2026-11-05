# Store s05 Shift Handover Note

Midday operational summary for store `s05` at simulation timestamp 2026-08-27 15:30:00 (timezone: America/Los_Angeles).

## Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active or closed drawer lifecycle in `register_sessions` (492 total network rows). |
| Reconciliation | Drawer audit logged in `register_reconciliations` and `cash_drawer_counts` (486 rows each). |
| Z-Report | Final end-of-day register settlement record; store `s05` holds 52 raw rows in `pos_s05_z_reports`. |
| Tender Rollup | Settled drawer payments logged in `pos_s05_tenders` across 2,171 transactions. |

## Metrics & Thresholds

- **Store s05 Gross Revenue** = SUM(`amount`) in `pos_s05_tickets`. Value: $26,196.34 across 2,244 tickets (average ticket $11.67).
- **Store s05 Tendered Total** = SUM(`amount`) in `pos_s05_tenders`. Value: $27,828.36 across 2,171 records (average tender $12.82).
- **Store s05 Line Item Volume** = SUM(`amount`) in `pos_s05_ticket_items`. Value: $26,916.15 across 5,903 items (average item $4.56).
- **Shift Labor Coverage** = COUNT(`time_punches`) per shift; network tracks 1,634 punches aligned to `shift_templates` running 05:30 to 13:00.

## Register Status Encodings

| Stored value | Meaning | Included in sales |
| --- | --- | --- |
| `pos_s05_tickets` | Standard store point-of-sale receipt (2,244 records). | Yes |
| `pos_s05_tenders` | Payment collection line item (2,171 records). | Yes |
| `receipt_voids` | Cancelled or voided ticket entry (400 total chain rows). | No |
| `refunds` | Processed customer refunds (48 chain records, total $352.00). | No |

## Reporting Caveats

- `pos_s05_z_reports` contains 52 batches through 2026-08-26; active midday sessions for 2026-08-27 remain open in `register_sessions`.
- The aggregate network comprises 24 registered POS devices across 26 stores; store `s05` uses terminal configs within `pos_terminal_configs` (18 configured units chain-wide).
- Discrepancies between `pos_s05_tickets` ($26,196.34) and `pos_s05_tenders` ($27,828.36) reflect tip additions and split-tenders before final end-of-day Z-report reconciliation.