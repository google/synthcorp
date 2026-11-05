# Head Office Consolidated Operations Review - Week Ending 2026-08-14 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Company Network | Corporate-operated footprint comprising 8 POS store streams (`pos_s01` through `pos_s08`). |
| Franchise Network | 12 franchisee operators (`fr_f01` to `fr_f12`) reporting via `franchise_daily_sales_reports`. |
| Weekly Pack | Reporting pack submission by franchise operator (2 weekly packs logged per franchisee). |
| Net Pour Margin | Daily store beverage efficiency tracked in `rpt_net_pour_margin_daily`. |

## Bespoke Metric Formulas

- **Net Sales** = SUM(`net_sales`); recorded at $47,685.81 (5,137 receipts) for W/E 2026-08-07, and $60,665.80 (5,124 receipts) for W/E 2026-08-14.
- **Tax Collected** = SUM(`tax_collected`); recorded at $4,056.15 (W/E 2026-08-07) and $5,157.82 (W/E 2026-08-14).
- **Franchise Daily Ticket Baseline** = SUM(`gross_amount`) ÷ COUNT(`records`); fixed benchmark of $58.13 across 156 records ($9,068.00 total).
- **Corporate Average Ticket** = SUM(`receipt_amount`) ÷ COUNT(`receipt_id`); historical baseline of $10.42 across 10,627 receipts ($110,721.55 total).

## Status and Category Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ACTIVE_L2` | Active franchise territory license (12 agreements across 12 franchisees). | No |
| `ZREL` | Validated ticket release status in daily audit views (`view_member_zrel_count_2026_08_08` to `08_14`). | Yes |
| `Tier 1` | Baseline membership tier (3 total tiers configured in `dim_loyalty_tier` for 800 members). | Yes |
| `Tier 2` / `Tier 3` | Elevated loyalty status tiers based on points ledger activity. | Yes |

## Reporting Caveats

- Simulation run timestamp is 2026-08-14 17:00:00; underlying raw POS tables (`pos_tickets_raw`, Z-reports) run through 2026-08-13.
- Franchise daily reports cover 13 operating days per operator (2026-08-01 through 2026-08-13); week 2 reconciliation finalizes 2026-08-15.
- Aggregator delivery volumes (DD: 790 orders; UE: 728 orders) represent channel gross receipts prior to partner adjustments.
- Catering sales account for 2 completed orders ($570.75 total, 7 order lines) and must not be blended into retail counter footfall metrics.