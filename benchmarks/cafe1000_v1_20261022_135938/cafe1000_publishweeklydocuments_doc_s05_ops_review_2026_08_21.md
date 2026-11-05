# Store s05 Operations Review - Week Ending 2026-08-21 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Throughput | Completed customer orders logged in `pos_s05_tickets` during store operating hours. |
| Sales Variance | Week-over-week percentage change in `net_sales` recorded in `weekly_store_sales_summary`. |
| Scheduled Labor | Total planned shift allocation in `shift_assignments` versus punches in `time_punches`. |
| CSAT Rating | Guest sentiment score recorded in `survey_responses` linked via `customer_surveys`. |

## 2. Metrics & Formulas

- **Daily Throughput**: `COUNT(ticket_id)` from `pos_s05_tickets`; target is >= 750 tickets per operating day.
- **Sales Variance**: `((net_sales - LAG(net_sales)) / LAG(net_sales)) * 100` from `weekly_store_sales_summary`; week ending 2026-08-21 grew +8.85% ($66,034.35 vs prior $60,665.80).
- **Average Ticket**: `SUM(net_sales) / SUM(receipt_count)`; reached $12.46 for 2026-08-21 ($66,034.35 / 5,299 receipts) vs $11.84 prior ($60,665.80 / 5,124 receipts).
- **Tax Ratio**: `SUM(tax_collected) / SUM(net_sales)`; benchmarked at 8.50% ($5,614.02 on $66,034.35 net sales).

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `CLOSED` | Balanced POS register session documented in `pos_s05_z_reports` (40 rows). | Yes |
| `VOID` | Canceled transaction line item in `receipt_voids` (316 rows). | No |
| `REFUND` | Processed transaction reversal in `refunds` (40 rows, $264.00 total). | No |
| `COMP` | Shift-level non-revenue beverage deduction tracked in `int_voids_and_comps`. | No |

## 4. Reporting Caveats

- Partition `pos_s05_tickets` isolates 1,707 store-specific records ($18,672.07 gross) through 2026-08-20; cross-store rollups must query `fct_receipts`.
- Simulation timestamp is 2026-08-21 17:00:00; activity between 17:00:00 and 18:00:00 is unbatched in `pos_export_batches`.
- Historic 3-week store net sales trend: $47,685.81 (W/E 2026-08-07), $60,665.80 (W/E 2026-08-14), and $66,034.35 (W/E 2026-08-21).
- Guest satisfaction aggregation is constrained to 24 `customer_surveys` and 144 `survey_responses`; do not join against empty `cs_satisfaction_ratings`.