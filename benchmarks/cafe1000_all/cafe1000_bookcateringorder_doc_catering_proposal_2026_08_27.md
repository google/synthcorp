# Catering Proposal Reference — 2026-08-27

## Terminology

| Term | Definition |
| --- | --- |
| Catering Account | Commercial entity record in `catering_accounts` (3 corporate accounts exist). |
| Catering Cost Center | Operational center in `dim_cost_center` / `cost_centers` (4 centers total) crediting revenue. |
| Proposal Line Item | Planned product selection mapped to `catering_order_items` (4 lines in proposal). |
| Guest Count | Sizing metric defining per-person yields (budgeted at 30 guests). |

## Bespoke Metrics

- **Per-Guest Spend** = SUM(`catering_order_items.price * quantity`) ÷ 30 guests.
- **Average Catering Order Value** = SUM(`catering_orders.total_amount`) ÷ COUNT(`catering_orders.id`); historical baseline is $472.00 (gross $1,888.00 across 4 orders).
- **Average Item Rate** = SUM(`catering_order_items.price`) ÷ COUNT(`catering_order_items.id`); historical baseline is $4.31 across 18 items ($77.50 gross).
- **Cost Center Allocation Rate** = 100% of order net total booked to the catering cost center via `dim_gl_account` (32 GL accounts total).

## Status Encodings

| Stored value | Meaning | Revenue Recognized |
| --- | --- | --- |
| `PROPOSED` | Sized quote created at 2026-08-27 10:00:00; 4 items for 30 guests. | No |
| `CONFIRMED` | Signed catering contract; inventory allocated. | No |
| `COMPLETED` | Delivered event in active window 2026-08-03 to 2026-08-21 (4 records). | Yes |
| `CANCELLED` | Terminated contract; reversed before dispatch. | No |

## Reporting Caveats

- As of simulation timestamp 2026-08-27 10:00:00, proposal drafts do not increment `catering_orders` (4 rows) or `catering_order_items` (18 rows).
- Historical catering orders span 2026-08-03 through 2026-08-21; proposals generated on 2026-08-27 cannot be joined to historical revenue tables.
- Recognized revenue must route strictly to one of the 4 cost centers defined in `dim_cost_center` without partial allocations across unassigned GL classes.
- Item selections are constrained to active catalog entities in `products` (40 rows) or `menu_items` (16 rows).