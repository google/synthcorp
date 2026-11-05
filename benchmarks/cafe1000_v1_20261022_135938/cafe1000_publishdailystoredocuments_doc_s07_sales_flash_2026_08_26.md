# Store s07 Daily Sales Flash Reference

## Terminology

| Term | Definition |
| --- | --- |
| Daily Sales Flash | Rapid summary table (`view_daily_sales_flash_summary_*`) tracking daily revenue across stores 1 through 8. |
| ZREL Net Sales | Register Z-report net sales amount (`zrel_net_sales`) finalized upon register drawer close. |
| Void Count | Total count of voided line or ticket transactions (`void_count`) flagged during a register shift. |

## Bespoke Metric Formulas & Thresholds

- **ZREL Net Sales** = SUM(`zrel_net_sales`) from `view_daily_sales_flash_summary_*`; Store 7 flash is $1,197.75 (8-store flash aggregate is $10,232.84).
- **Void Count** = SUM(`void_count`) from flash views; operational threshold is 0 for daily flash reporting.
- **Store 7 Average Ticket** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets`; cumulative benchmark is $11.46 ($24,084.80 across 2,102 tickets).
- **Store 7 Tender Capture** = SUM(`amount`) from `pos_s07_tenders`; cumulative ground-truth total is $25,605.84 across 2,026 records.

## Status Encodings

| Stored Value | Meaning | Counts in Sales Flash |
| --- | --- | --- |
| `ZREL` | Register Z-report net sales release entry. | Yes |
| `VOID` | Cancelled pre-tender transaction line; 386 corporate records in `receipt_voids`. | No (volume tracked only) |
| `REFUND` | Post-tender transaction return; 48 records totaling $352.00 in `refunds`. | No |

## Reporting Caveats

- Store 7 flash sales ($1,197.75) reflect daily register settlement, whereas cumulative store ticket gross is $24,084.80 across 50 Z-reports (2026-08-01 to 2026-08-25).
- Flash `void_count` is 0 across all 8 reporting stores, excluding post-settlement administrative voids.
- Item sales in `pos_s07_ticket_items` total $24,770.65 across 5,446 lines; variance against ticket totals stems from applied promotional discounts.
- Tenders recorded in `pos_s07_tenders` ($25,605.84) include sales tax and tip reconciliations omitted from net ZREL sales.