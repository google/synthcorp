# Franchisee Weekly Pack Summary — Franchisee f05 (Week Ending 2026-08-28)

Operational reference for franchisee `f05` based on system state at 2026-08-28 17:00:00 covering daily sales, labor, inventory, and settlement streams.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Weekly Pack | Aggregated 7-day reporting bundle stored in `fr_f05_weekly_pack` (4 historical runs). |
| Daily Sales Report | POS batch roll-up in `fr_f05_daily_sales` (27 rows, $1,518.00 cumulative gross sales). |
| Royalty Base | Net sales subject to contract terms under `franchise_agreements` (executed 2026-01-15). |
| Inventory Position | Ingredient and stock line balances logged across 162 rows in `fr_f05_daily_inventory`. |

## 2. Bespoke Metric Formulas & Thresholds

- **Weekly Net Sales** = SUM(`net_sales`) from `fr_f05_daily_sales` across the 7-day billing cycle; franchisee average ticket sits at $56.22 across 27 daily reporting cycles.
- **Franchise Royalty Base** = SUM(`royalty_base`) in `franchise_royalty_summary`; system-wide 48 summary rows total $248,880.00 (averaging $5,185.00 per franchisee-week).
- **Daily Labor Allocation** = SUM(`labor_hours`) tracked in `fr_f05_daily_labor` (27 daily records through 2026-08-27).
- **Settlement Net Distribution** = SUM(`net_amount`) in `card_settlements`; network-wide 224 batches total $5,631.20 (average ticket $25.14).

## 3. Status Encodings

| Stored value | Meaning | Counts toward royalty |
| --- | --- | --- |
| `ACTIVE` | Agreement executed 2026-01-15; currently enforceable across all 12 franchise territories. | Yes |
| `POSTED` | Daily store transaction verified in `franchise_daily_sales_reports` (324 total records). | Yes |
| `PENDING` | `royalty_statements` generated line awaiting monthly billing reconciliation ($0.00 balance). | No |
| `ZREL` | Zero-price promotional reward scan logged during daily register audits. | No |

## 4. Reporting Caveats

- `fr_f05_daily_sales` currently contains 27 days of data spanning 2026-08-01 to 2026-08-27; the final day (2026-08-28) remains open prior to the 18:00:00 weekly cut.
- `royalty_statements` holds 12 monthly statement headers currently showing $0.00, while weekly royalty accruals reside in `franchise_royalty_summary`.
- `franchise_fee_schedules` has 0 rows; calculations derive directly from terms established in `franchise_agreements`.
- Weekly compliance validations rely on `view_weekly_franchise_compliance_2026_08_28` containing 324 audit records.