# Warehouse Mart Release Note — Week 2

## Terminology

| Term | Definition |
| --- | --- |
| `ZDIAL` | Grinder calibration pour recorded during dial-in; isolated in `rpt_dial_in_wastage_daily`. |
| Voided Receipt | Cancelled transaction recorded in `receipt_voids` (255 rows) or `pos_voids_raw` (223 rows). |
| Net Pour Margin | Daily beverage margin metric reported in `rpt_net_pour_margin_daily` (72 rows). |
| Store Daily Sales | Store-level sales aggregate calculated in `rpt_daily_sales_by_store` (72 rows). |

## Metric Formulas and Thresholds

- **Net Pour Margin** = (`gross_bev_sales` − (`cogs_bev` − `dial_in_cost`)) / `gross_bev_sales` from `rpt_net_pour_margin_daily`; `ZDIAL` pour costs are excluded from the subtracted COGS.
- **Store Daily Sales Aggregate** = SUM(`gross_sales`) from `fct_receipts` filtered by `receipt_id NOT IN (SELECT receipt_id FROM receipt_voids)`.
- **Void Rate Daily** = SUM(`void_amount`) / SUM(`gross_sales`) tracking 72 rows totaling $1,309.00 in `rpt_void_rate_daily`.

## Status Encodings

| Stored value | Meaning | Counts toward sales/margin |
| --- | --- | --- |
| `ZDIAL` | Grinder calibration pour; excluded from margin subtraction in `rpt_net_pour_margin_daily` | No |
| `VOID` | Voided transaction; excluded from sales totals in `rpt_daily_sales_by_store` | No |
| `COMPLETED` | Settled transaction; included in `fct_receipts` (6,378 rows, $74,200.41 gross) | Yes |

## Reporting Caveats

- Both `rpt_net_pour_margin_daily` and `rpt_daily_sales_by_store` run across the 2026-08-08 to 2026-08-16 window with 72 rows each.
- `receipt_voids` contains 255 rows against 12,953 total receipts; joining raw POS transactions without void exclusion overstates store revenue.
- Pours marked `ZDIAL` populate `rpt_dial_in_wastage_daily` (72 rows) and must not be deducted as standard beverage wastage.