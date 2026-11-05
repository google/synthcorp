# Store s08 Shift Handover Reference Note

Operational snapshot for Store s08 as of simulation timestamp 2026-08-21 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active drawer period tracked in `register_sessions` (378 chain-wide rows; earliest 2026-08-01, latest 2026-08-21). |
| Z-Report | Final end-of-shift register closure report stored in `pos_z_reports` and store-specific `pos_s08_z_reports` (40 rows). |
| Drawer Reconciliation | Count balance audit recorded in `register_reconciliations` (378 rows) against `cash_drawer_counts` (378 rows). |
| Shift Assignment | Scheduled partner coverage row from `shift_assignments` (1,295 rows) matched to `time_punches` (1,295 rows). |

## 2. Bespoke Metrics & Formulas

- **Store s08 Ticket Average**: `pos_s08_tickets.gross_amount` ÷ volume = $19,621.89 ÷ 1,823 tickets = $10.76 average ticket.
- **Store s08 Tender Average**: `pos_s08_tenders.amount` ÷ volume = $20,924.98 ÷ 1,763 tenders = $11.87 average tender.
- **Store s08 Item Unit Price**: `pos_s08_ticket_items.amount` ÷ volume = $20,213.85 ÷ 4,487 items = $4.50 average item.
- **Network Cash Drawer Variance**: SUM(`int_cash_variances.variance_amount`) across 234 records = -$18.00 (average -$0.08 per drawer).
- **Tip Pool Accrual**: SUM(`tip_pools.amount`) across 168 records = $28,173.11 (average $167.70 per pool).

## 3. Register & Shift Encodings

| Stored Value | Meaning | Counts Toward Register Net |
| --- | --- | --- |
| `pos_s08_tickets` | Closed POS tickets (1,823 rows, $19,621.89 gross) | Yes |
| `pos_s08_tenders` | Tender settlements (1,763 rows, $20,924.98 gross) | Yes |
| `receipt_voids` | Cancelled pre-tender transactions (316 chain rows) | No |
| `refunds` | Processed customer refunds (40 chain rows, $264.00) | Deducts from net |

## 4. Reporting Caveats

- `pos_s08_z_reports` covers 40 completed reports between 2026-08-01 and 2026-08-20; midday 2026-08-21 sessions remain unclosed until EOD.
- `pos_sync_errors` records 10 unmerged terminal errors network-wide; verify terminal sync before reconciling midday cash drawers.
- Shift punches in `sched_time_clock` (1,233 records) and `sched_breaks` (1,233 records) track independently from raw `time_punches` (1,295 records).
- Chain POS hardware is fixed across 18 terminals in `registers` and `pos_terminal_configs` across 26 total stores.