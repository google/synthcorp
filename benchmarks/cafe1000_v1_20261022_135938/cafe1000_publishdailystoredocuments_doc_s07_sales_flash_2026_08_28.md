# Store s07 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Register-released net revenue after applied line item discounts. |
| Void Count | Total count of voided line entries prior to register reconciliation. |
| Daily Sales Flash | Daily summary reported across 8 stores via `view_daily_sales_flash_summary_YYYY_MM_DD`. |
| Z-Report | End-of-shift register settlement read from `pos_s07_z_reports` (54 total batches). |

## 2. Bespoke Metric Formulas and Thresholds

- **ZREL Net Sales** = SUM(`pos_s07_ticket_items.item_price` * `quantity`) − SUM(`pos_discounts_raw.discount_amount`) for tickets marked `ZREL`. Store 7 benchmark is 1137.72.
- **Total Void Count** = COUNT(`pos_voids_raw.ticket_id`) where status is `VOID`. Benchmark threshold is 0 voids (all stores 1–8 reported 0).
- **Store 7 Flash Variance** = ABS(SUM(`pos_s07_tenders.tender_amount`) − SUM(`pos_s07_tickets.ticket_total`)); alerts finance when variance exceeds $0.00.

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Finalized register release sales line | Yes |
| `VOID` | Cancelled or voided ticket item (`pos_voids_raw`) | No |
| `COMP` | Complimentary shift allowance | No |
| `ACTIVE_L2` | Active store register connection state | No |

## 4. Reporting Caveats

- Store 7 operational totals from 2026-08-01 through 2026-08-27 contain 2,284 tickets ($26,630.70), 6,016 ticket items ($27,405.95), and 2,202 tenders ($28,297.41) across 54 Z-reports.
- Daily flash summaries run across exactly 8 stores; benchmark store flash figures are Store 1 (1523.91), Store 2 (1685.49), Store 3 (1216.78), Store 4 (1050.70), Store 5 (1210.57), Store 6 (1202.31), Store 7 (1137.72), and Store 8 (1150.93).
- System-wide void tracking spans 414 `receipt_voids` and 373 `pos_voids_raw` records, but flash summary reports 0 voids for Store 7.
- Receipts created after daily reconciliation cut-off roll to the next reporting day as of simulation timestamp 2026-08-28 15:30:00.