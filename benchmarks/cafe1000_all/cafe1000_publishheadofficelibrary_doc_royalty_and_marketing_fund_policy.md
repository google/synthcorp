# Royalty and Marketing Fund Policy Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Royalty Base | Exactly equal to `net_sales`; excludes sales taxes, customer tips, and post-sale refunds. |
| Royalty Fee | Percentage-based recurring assessment levied on the periodic Royalty Base. |
| Marketing Fund Contribution | Assessment levied on the Royalty Base earmarked for brand-wide marketing. |
| Franchise Agreement | Operational contract governing store rights; 12 agreements effective 2026-01-15. |

## 2. Metrics and Formulas

- **Royalty Base** = `net_sales` exactly, read directly from store daily sales reporting.
- **Royalty Fee Due** = `net_sales` × `royalty_rate` defined per franchise agreement schedule.
- **Marketing Contribution Due** = `net_sales` × `marketing_fund_rate` defined per franchise agreement schedule.
- **Total Franchise Assessment** = `royalty_fee_due` + `marketing_contribution_due`, assessed on monthly cycles.

## 3. Status Encodings

| Stored value | Meaning | Counts toward base |
| --- | --- | --- |
| `ACTIVE` | Operational store under active agreement (12 `franchise_agreements`). | Yes |
| `PENDING` | Assessment calculated on `net_sales` awaiting statement clearance. | Yes |
| `EXEMPT` | Intercompany or wholesale transfer excluded from store `net_sales`. | No |
| `TERMINATED` | Closed store or dissolved territory; ceases fee calculations. | No |

## 4. Reporting Caveats

- `royalty_statements`, `royalty_statement_lines`, and `marketing_fund_contributions` hold 0 rows as of 2026-08-01 05:00:00.
- Royalty Base equals `net_sales` 1:1; do not subtract store labor, wastage, promotions, or operating expenses.
- Current footprint spans 12 `franchisees`, 12 `franchise_territories`, and 20 `stores` (all in America/Los_Angeles timezone) across 6 `districts` and 3 `regions`.
- All 12 recorded `franchise_agreements` share an identical commencement date of 2026-01-15.