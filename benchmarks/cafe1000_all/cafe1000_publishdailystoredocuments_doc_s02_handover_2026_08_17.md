# Store s02 Shift Handover Reference Note

## Terminology

| Term | Definition |
| --- | --- |
| Handover Session | Midday shift transfer window terminating at simulation timestamp 2026-08-17 15:30:00. |
| Register Session | Active POS cashier drawer assignment recorded in `register_sessions` (306 chain-wide rows). |
| Z-Report | Terminal closeout reconciliation record in `pos_s02_z_reports` (48 store records). |
| Drawer Count | Cash audit record tracked in `cash_drawer_counts` and `bb_tbl_drawer_count`. |

## Metrics and Thresholds

- **Store s02 Average Ticket** = SUM(`total_amount`) / COUNT(`ticket_id`) from `pos_s02_tickets`; target baseline is $10.42 across 1,996 tickets totaling $20,798.50.
- **Store s02 Tender Variance** = SUM(`tender_amount`) - SUM(`ticket_amount`) comparing `pos_s02_tenders` ($22,019.97 across 1,916 records) to `pos_s02_tickets` ($20,798.50).
- **Item Basket Depth** = COUNT(`item_id`) / COUNT(`ticket_id`) reading `pos_s02_ticket_items` and `pos_s02_tickets`; evaluates to 2.39 items/ticket (4,773 items over 1,996 tickets).
- **Staffing Punch Compliance** = COUNT(`punch_id`) / COUNT(`shift_id`) reading `time_punches` against `shift_assignments`; store target is 1.00 (1,044 punches across 1,044 assignments).

## Status Encodings

| Stored Value | Meaning | Counts Toward Handover Close |
| --- | --- | --- |
| `ZREL` | Reconciled register batch report ready for posting | Yes |
| `CLOSED` | Shift session reconciled with drawer count logged | Yes |
| `OPEN` | Active midday drawer session in progress | No |
| `VOID` | Cancelled order line recorded in `pos_voids_raw` | No |

## Reporting Caveats

- `pos_s02_tickets` spans 2026-08-01 through 2026-08-16; midday transactions for 2026-08-17 remain unbatched prior to daily close.
- Cumulative chain cash drawer variance in `int_cash_variances` is -$15.00 across 162 records; Store s02 drawer discrepancies must be audited against this pool.
- Tender totals in `pos_s02_tenders` ($22,019.97) exceed ticket totals ($20,798.50) due to tip line items and gift card splits.
- Store s02 operates terminal configurations mapped from 18 chain-wide registers; individual terminal drift flags after 16 daily cycles.