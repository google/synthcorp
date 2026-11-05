# Store s04 Daily Sales Flash & Revenue Reconciliation

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net sales extracted from terminal Z-reports after deducting promotions and line voids. |
| Daily Sales Flash | Same-day revenue snapshot aggregated across active retail stores 1 through 8. |
| Void Count | Total voided transaction lines logged in terminal registers before settlement. |
| Register Reconciliation | End-of-day drawer balancing record comparing tenders to terminal batch totals. |

## 2. Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`pos_ticket_items_raw.line_total`) − SUM(`pos_discounts_raw.discount_amount`) filtered by completed Z-session; Store 4 flash reports $1,021.42 (network flash total: $10,232.84 across stores 1–8).
- **Flash Void Count** = COUNT(`pos_voids_raw.void_id`) within current business day; Store 4 flash void count is 0 (all 8 flash stores report 0).
- **POS Ticket Total** = SUM(`pos_s04_tickets.total_amount`); Store 4 cumulative volume is 2,086 tickets totaling $23,932.33 (average ticket $11.47).
- **POS Tender Total** = SUM(`pos_s04_tenders.amount`); Store 4 cumulative volume is 1,997 tender records totaling $25,311.23 (average tender $12.67).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Z-report released net sales total | Yes |
| `COMP` | Complimentary item override logged at POS | No |
| `VOID` | Cancelled pre-tender transaction line | No |
| `REFUND` | Post-tender reversed transaction in `refunds` | No |

## 4. Reporting Caveats

- `pos_s04_z_reports` contains 50 records covering 2026-08-01 to 2026-08-25; August 26 flash metrics reflect unfinalized register sessions prior to EOD reconciliation.
- Daily flash reports 0 voids for Store 4, whereas historical system tables record 386 total rows in `receipt_voids` and 348 in `pos_voids_raw`.
- Cumulative `pos_s04_tenders` ($25,311.23) exceeds `pos_s04_tickets` ($23,932.33) due to tip pool additions ($35,947.77 systemwide) and sales tax collections.
- Store 4 flash net sales ($1,021.42) ranks 6th among peer flash stores: Store 1 ($1,984.69), Store 2 ($1,665.94), Store 5 ($1,302.89), Store 7 ($1,197.75), Store 3 ($1,088.09), Store 8 ($1,007.36), and Store 6 ($964.70).