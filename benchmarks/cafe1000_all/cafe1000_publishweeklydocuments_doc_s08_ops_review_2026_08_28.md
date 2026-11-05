# Store s08 Operations Review - Week Ending 2026-08-28 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Net Sales | Aggregated sum of settled receipts excluding taxes from `weekly_store_sales_summary`. |
| POS Raw Throughput | Physical counter orders captured directly in `pos_s08_tickets` (2,356 rows, $26,916.60 gross). |
| Z-Report Reconciliation | End-of-shift register reconciliations recorded in `pos_s08_z_reports` (54 rows). |
| Labor Summary | Daily employee work hours aggregated in `labor_daily_summary_by_store` and `int_labor_hours`. |

## 2. Metric Formulas and Thresholds

- **Weekly Net Sales** = SUM(`net_sales`) from `weekly_store_sales_summary`; current week ending 2026-08-28 reached $71,201.08 against 5,044 receipts.
- **Sales Variance (WoW)** = (`net_sales` - LAG(`net_sales`)) / LAG(`net_sales`); current week saw +7.82% growth over prior week ($66,034.35).
- **Tax Rate Compliance** = SUM(`tax_collected`) / SUM(`net_sales`); fixed at 8.50% ($6,053.13 tax on $71,201.08 net sales).
- **Counter Ticket Average** = SUM(`pos_s08_tickets.gross_amount`) / COUNT(`pos_s08_tickets.ticket_id`); store s08 register throughput baseline is $11.42.

## 3. Status Encodings

| Stored Value | Meaning | Counts Toward Review |
| --- | --- | --- |
| `ZREL` | Zero-value redemption or loyalty voucher cycle (`member_zrel_count`). | No |
| `ACTIVE_L2` | Valid register session status in `register_sessions`. | Yes |
| `COMPLETED` | Settled transaction in `pos_s08_tenders` (2,276 records). | Yes |
| `VOID` | Cancelled order before cash drawer count (`receipt_voids`). | No |

## 4. Reporting Caveats

- Simulation cut-off timestamp is 2026-08-28 17:00:00; operational transactions between 17:00:00 and 18:00:00 are unclosed.
- `pos_s08_tickets` captures in-store POS register transactions through 2026-08-27; weekly rollups include omnichannel delivery routes.
- Guest satisfaction tickets (`zd_satisfaction_ratings`: 536 rows) require joining `int_ticket_sla` to filter store s08 specific escalations.
- Historical weekly net sales advanced sequentially: $47,685.81 (W1), $60,665.80 (W2), $66,034.35 (W3), to $71,201.08 (W4).