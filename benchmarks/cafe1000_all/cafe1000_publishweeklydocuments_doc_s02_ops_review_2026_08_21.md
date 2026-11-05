# Store s02 Operations Review - Week Ending 2026-08-21 18:00:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Throughput | Completed register transactions counted via `receipt_count` or `pos_s02_tickets`. |
| Net Sales | Revenue net of line discounts and voids, mapped to `net_sales`. |
| Sales Variance | Period-over-period percentage shift in `net_sales`. |
| Labor Hours | Worked employee time aggregated from `time_punches` into `int_labor_hours`. |

## 2. Metric Formulas and Thresholds

- **Weekly Sales Variance**: (`net_sales` - LAG(`net_sales`)) / LAG(`net_sales`). Week ending 2026-08-21 ($66,034.35) increased +8.85% over week ending 2026-08-14 ($60,665.80); week ending 2026-08-14 increased +27.22% over week ending 2026-08-07 ($47,685.81).
- **Average Ticket**: `net_sales` / `receipt_count`. Target is ≥ $10.00. Store s02 averaged $12.46 in week ending 2026-08-21 (5,299 receipts), $11.84 in week ending 2026-08-14 (5,124 receipts), and $9.28 in week ending 2026-08-07 (5,137 receipts). Raw POS tickets in `pos_s02_tickets` average $10.87 across 2,537 rows.
- **Effective Tax Ratio**: `tax_collected` / `net_sales`. Must evaluate to 0.0850 (8.5%). Observed: $5,614.02 / $66,034.35 (8.50%) on 2026-08-21; $5,157.82 / $60,665.80 (8.50%) on 2026-08-14; $4,056.15 / $47,685.81 (8.51%) on 2026-08-07.
- **POS Tender Variance**: SUM(`pos_s02_tenders`.`amount`) - SUM(`pos_s02_tickets`.`total`). Store s02 totals $29,285.99 across 2,450 tenders against $27,587.74 across 2,537 tickets.

## 3. Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `completed` | Successfully tendered receipt in `receipts`. | Yes |
| `ZREL` | Loyalty profile released for redemption tracking. | Yes |
| `voided` | Voided before tender; tracked in `receipt_voids` (316 rows). | No |
| `refunded` | Post-tender reversal; logged in `refunds` (40 rows, $264.00 total). | No |

## 4. Reporting Caveats

- Simulation cut-off is 2026-08-21 17:00:00; final day daily summaries and `pos_s02_z_reports` (60 rows through 2026-08-20) lack the final operating hour.
- `cs_satisfaction_ratings` has 0 rows; guest satisfaction relies on `survey_responses` (144 rows) and `zd_satisfaction_ratings` (408 rows).
- Multi-channel `receipt_count` (5,299) exceeds store counter POS rows (`pos_s02_tickets` has 2,537 rows) due to external mobile and delivery routing.