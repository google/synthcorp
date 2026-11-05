# Store s05 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register Z-report net revenue aggregated across closed sessions. |
| Void Count | Total tally of cancelled tickets recorded prior to tender finalization. |
| Sales Flash | Daily preliminary revenue extract across operational units prior to formal ledger posting. |

## 2. Metric Formulas

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from daily flash feeds; Store s05 (`store_id` = 5) evaluates to $792.51 against a multi-store cluster total of $8,965.83.
- **Daily Void Count** = SUM(`void_count`) from POS flash records; evaluates to 0 for Store s05 (`store_id` = 5).
- **Average Ticket Value** = SUM(`pos_s05_tickets.total_amount` = $14,238.30) ÷ COUNT(`pos_s05_tickets.ticket_id` = 1,350), yielding $10.55 per ticket.
- **Tender Variance** = SUM(`pos_s05_tenders.amount` = $15,056.34) − SUM(`pos_s05_tickets.total_amount` = $14,238.30), accounting for tips and fees across 1,304 tenders.

## 3. Status Encodings

| Stored Value | Meaning | Counts toward revenue |
| --- | --- | --- |
| `ZREL` | Register closure net sales entry | Yes |
| `VOID` | Cancelled order transaction prior to settlement | No |
| `REFUND` | Settled line or ticket post-sale refund | No |

## 4. Reporting Caveats

- Flash data for Store s05 (`store_id` = 5) reports exactly $792.51 net sales and 0 voids; all peer stores in the snapshot (`store_id` 1 through 8) also report 0 voids.
- Accumulated operational history for Store s05 spans 1,350 tickets, 3,260 line items ($14,626.05), and 32 Z-reports covering 2026-08-01 through 2026-08-16.
- Total tender value ($15,056.34) exceeds ticket amounts ($14,238.30) due to gratuity pools and adjustments.
- Flash metrics reflect daily operational snapshots; register reconciliation relies on 306 network-wide sessions and 270 aggregate POS Z-reports.