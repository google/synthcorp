# Store s05 Operations Review - Week Ending 2026-08-28 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Throughput | Total customer checkouts recorded in `receipt_count` (5,044 in current week). |
| Net Sales | Revenue excluding tax, recorded in `net_sales` ($71,201.08 for week ending 2026-08-28). |
| Sales Variance | Period-over-period difference in `net_sales` against prior weekly close ($66,034.35). |
| Z-Report Session | End-of-day register reconciliation logged in `pos_s05_z_reports` (54 cumulative sessions through 2026-08-27). |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Size** = `net_sales` / `receipt_count`; store s05 achieved $14.12 for week ending 2026-08-28, compared to $12.46 for week ending 2026-08-21.
- **Weekly Sales Growth** = (`net_sales` − LAG(`net_sales`)) / LAG(`net_sales`); target is ≥ 0.05, week ending 2026-08-28 reached +7.82% ($71,201.08 vs $66,034.35).
- **Effective Tax Rate** = `tax_collected` / `net_sales`; fixed threshold is 0.0850 ($6,053.13 tax on $71,201.08 net sales).
- **Ticket Item Intensity** = COUNT(`pos_s05_ticket_items`) / COUNT(`pos_s05_tickets`); store s05 baseline is 2.64 items per ticket (6,140 items across 2,322 tickets).

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Sales |
| --- | --- | --- |
| `COMPLETED` | Settled register transaction with tender recorded in `pos_s05_tenders`. | Yes |
| `VOID` | Cancelled line or ticket captured in daily `void_count_2026_08_28`. | No |
| `REFUND` | Post-tender reversal transaction recorded in `refunds`. | No |
| `ZREL` | Zero-value member reward redemption logged in `member_zrel_count_2026_08_28`. | No |

## 4. Reporting Caveats

- `pos_s05_z_reports` includes 54 sessions through 2026-08-27; transactions between 2026-08-27 close and 2026-08-28 18:00:00 remain unclosed in raw registers.
- All store operations and timestamps run on the `America/Los_Angeles` timezone.
- Four complete weekly periods are tracked in `weekly_store_sales_summary`: 2026-08-07 ($47,685.81), 2026-08-14 ($60,665.80), 2026-08-21 ($66,034.35), and 2026-08-28 ($71,201.08).
- Channel delivery orders settle through external vendor audits (`ext_dd_reconciliation_20260826` and `ext_ue_reconciliation_20260826`) and exclude counter tips.