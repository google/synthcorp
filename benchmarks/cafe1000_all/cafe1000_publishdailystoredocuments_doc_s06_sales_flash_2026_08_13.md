# Store s06 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Rapid day-close sales and void extract compiled prior to full general ledger posting. |
| ZREL Net Sales | Net revenue confirmed and released via register Z-reports after terminal batch close. |
| Void Count | Sum of invalidated transactions recorded in POS void logs for the operational date. |
| Z-Report | Finalized end-of-day register balancing record from `pos_z_reports` / terminal shards. |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`net_sales`) from released Z-reports; Store s06 posts `989.91` (Store 1: `1310.31`, Store 2: `1295.89`, Store 3: `908.07`, Store 4: `790.94`, Store 5: `824.13`, Store 7: `982.43`, Store 8: `986.71`).
- **Total Void Count** = COUNT(`void_id`) from register void activity; Store s06 posts `0` (all 8 flash stores currently report `0`).
- **Store s06 Average Ticket** = SUM(`pos_s06_tickets.gross_amount`) ÷ COUNT(`pos_s06_tickets.ticket_id`); evaluates to $10.29 ($10,214.68 total across 993 tickets).
- **Tender Variance** = SUM(`pos_s06_tenders.amount`) − SUM(`pos_s06_tickets.amount`); evaluates to +$623.99 ($10,838.67 across 961 tenders vs $10,214.68 across 993 tickets).

## 3. Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `ZREL` | Z-Report Released: register reconciliation complete and balance locked. | Yes |
| `OPEN` | Active register session in `register_sessions`; unreconciled. | No |
| `VOID` | Cancelled order line or ticket in `receipt_voids` or `pos_voids_raw`. | No |

## 4. Reporting Caveats

- Store s06 historical volume spans 2026-08-01 through 2026-08-12 with 24 Z-reports; daily flash reflects single-day snapshot `989.91`.
- `pos_s06_ticket_items` records 2,356 items totaling $10,533.05 (avg $4.47); do not equate item gross with flash net sales.
- System-wide `pos_voids_raw` holds 169 records and `receipt_voids` holds 195 records, but flash `void_count` is 0 when no voids occur in the window.
- Flash metrics precede external settlement reconciliation from `card_settlements` and `bank_statement_lines`.