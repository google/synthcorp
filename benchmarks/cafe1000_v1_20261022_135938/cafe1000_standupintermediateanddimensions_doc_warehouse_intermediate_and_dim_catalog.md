# Warehouse Architectural Specification: Intermediate & Dimension Models

Specification for 30 intermediate transformation models (`int_*`) and 20 enterprise dimension models (`dim_*`) across analytical layers.

## Terminology

| Term | Definition |
| --- | --- |
| `int_` Models | 30 unified transformation tables resolving cross-channel schema variance prior to dimensional loading. |
| `dim_` Models | 20 enterprise conformer dimensions implementing business keys and warehouse surrogate keys. |
| Surrogate Key | MD5 or SHA256 hash across natural business keys and source system identifiers. |
| Operational Window | The primary transaction snapshot window covering 2026-08-01 through 2026-08-08. |

## Bespoke Metric Formulas & Thresholds

- **Gross POS Ticket Average**: SUM(`pos_tickets_raw` revenue) ÷ COUNT(`pos_tickets_raw`), yielding exactly $9.48 across 6,123 receipts ($58,062.50 gross).
- **Franchise Daily Average Ticket**: SUM(`franchise_daily_sales_reports.gross_sales`) ÷ COUNT(`franchise_daily_sales_reports`), evaluating to $57.48 across 84 records ($4,828.00 gross).
- **Wholesale Order Margin**: (SUM(`wholesale_orders.amount`) − wholesale cost) ÷ SUM(`wholesale_orders.amount`), tracking $22,200.00 volume across 74 orders.
- **E-Commerce Ticket Size**: SUM(`web_orders.order_amount`) ÷ COUNT(`web_orders.order_id`), baseline at $49.09 across 304 web transactions ($14,922.00 total).

## Status Code and Category Encodings

| Stored value | Meaning | Counts in Core Warehouse |
| --- | --- | --- |
| `ZREL` | Zero-revenue loyalty redemption receipt. | Yes (in `view_member_zrel_count_2026_08_08`) |
| `ACTIVE_L2` | Active loyalty account status. | Yes (in `dim_customer`) |
| `dim_status_code` | Conformed dimension covering 8 enterprise status records. | Yes |
| `dim_loyalty_tier` | Tier lookup table containing exactly 3 active tier classifications. | Yes |

## Reporting Caveats

- `dim_store` contains 21 rows, whereas operational `stores` contains 20 rows due to 1 warehouse corporate rollup record.
- Intermediate tables currently hold 0 populated rows during daylight simulation staging; queries must fall back to staging (`stg_*`) or raw operational tables (`pos_tickets_raw`, `receipts`).
- `dim_date` covers 123 calendar records; all store timestamps operate under `America/Los_Angeles` timezone.
- Third-party delivery aggregators DoorDash (`dd_orders`, 451 rows, $3,883.00) and UberEats (`ue_orders`, 418 rows, $3,518.00) reconcile via `ext_*` staging tables with exactly 20 reconciliation rows each.