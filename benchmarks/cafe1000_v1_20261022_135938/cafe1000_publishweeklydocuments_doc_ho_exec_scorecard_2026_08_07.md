# Executive Scorecard Commentary - Week Ending 2026-08-07 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Company Store | Operating retail footprint; 20 active stores across 3 regions and 6 districts. |
| Franchise Network | 12 franchisees holding 12 franchise agreements and 12 defined territories. |
| Net POS Sales | Store register revenue net of tax, totaling $47,685.81 across 5,137 completed receipts. |
| Wholesale Channel | B2B accounts; 40 active wholesale accounts across 3 price tiers generating 66 orders. |

## Bespoke Metrics and Formulas

- **Store Net Sales** = SUM(`net_sales`) from qualifying POS receipts: $47,685.81 (5,137 receipts, week start 2026-08-01 to week end 2026-08-07); exceeds enterprise revenue target of $40,000.00 defined in `budget_lines`.
- **Tax Remittance Accrual** = SUM(`tax_collected`) from POS receipts: $4,056.15 for the reporting period.
- **Franchise Network Sales** = SUM(`gross_sales`) from `franchise_daily_sales_reports`: $4,096.00 across 72 daily logs (average ticket $56.89).
- **Wholesale Gross Revenue** = SUM(`total_amount`) from `wholesale_invoices`: $19,800.00 across 66 invoices (average $300.00).
- **EBITDA Cash Trajectory** = Net sales ($47,685.81) less COGS supplier invoices ($29,943.84 across 112 `supplier_invoices`) and AP payments disbursed ($2,230.93 across 9 payments).

## Network Status and Portfolio Encodings

| Stored value | Meaning | Counts toward expansion |
| --- | --- | --- |
| `stores` (20) | Active company-operated coffee houses across 2 brands. | Yes |
| `properties` (26) | Leased real estate portfolio totaling $45,350.00 commitment value. | Yes |
| `leases` (26) | Executed lease contracts tied to 4 commercial landlords. | Yes |
| `franchisees` (12) | Contracted partner operators with active operational agreements. | Yes |

## Reporting Caveats

- Weekly scorecard window covers 2026-08-01 through 2026-08-07; total register volume of 5,320 receipts contains 106 voids and 8 refunds ($24.00), leaving 5,137 settled net sales receipts.
- Franchise daily sales reporting reflects 72 reports covering 2026-08-01 through 2026-08-06; 2026-08-07 franchisee packs remain unsubmitted.
- Digital delivery net receipts exclude delivery platform disputes ($33.70 across 23 `dd_adjustments` and $33.15 across 20 `ue_disputes`).
- Capital expenditure additions remain stationary across 4 capex projects and 4 depreciation schedules ($7,950.00).