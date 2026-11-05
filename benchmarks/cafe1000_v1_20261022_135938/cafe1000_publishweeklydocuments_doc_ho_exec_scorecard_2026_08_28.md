# Executive Scorecard Commentary - Week Ending 2026-08-28 18:00:00

## 1. Enterprise Terminology

| Term | Definition |
| --- | --- |
| Net Sales | POS register transaction total excluding tax and minus refunds (`net_sales`). |
| Network Estate | Operating store count across 2 brands, 3 regions, and 6 districts (`stores` = 26). |
| Franchise Territory | Contracted territory operating under an executed franchise agreement (`franchise_agreements` = 12). |
| Wholesale Invoiced | Commercial coffee orders fulfilled and invoiced (`wholesale_invoices` = 245, $73,500.00). |

## 2. Metric Formulas and Trajectories

- **Weekly Net Sales Trajectory** = SUM(`net_sales`) across network stores: $47,685.81 (Wk 1 ending 2026-08-07), $60,665.80 (Wk 2 ending 2026-08-14), $66,034.35 (Wk 3 ending 2026-08-21), and $71,201.08 (Wk 4 ending 2026-08-28).
- **Average Ticket Value** = `net_sales` ÷ `receipt_count`; stands at $14.12 for week ending 2026-08-28 (5,044 receipts).
- **Effective Tax Rate** = `tax_collected` ÷ `net_sales`; steady at 8.50% ($6,053.13 collected on $71,201.08 net sales in Wk 4).
- **Payroll Outlay to EBITDA** = SUM(`gross_pay`) from `payroll_runs`; recorded at $125,742.75 for 112 employees on 2026-08-28.

## 3. Operational Encodings

| Stored Value | Meaning | Counts Toward Enterprise KPIs |
| --- | --- | --- |
| `America/Los_Angeles` | Operational timezone across all 26 store locations and properties. | Yes |
| `ZREL` | Active loyalty member status evaluated in daily audit verification views. | Yes |
| `2026-01-15` | Fixed effective agreement date across all 12 franchise territories. | Yes |

## 4. Reporting Caveats

- Total store count is stationary at 26 sites and 26 leases; `build_out_projects` and `store_openings` show 0 active records.
- 12 posted `royalty_statements` reflect $0.00 billed gross amount pending final franchisee reconciliation.
- Four-week consolidated receipt total is 20,604 tickets versus 22,399 raw records in `receipts` due to intraday transactions.
- Franchise daily sales reports include 324 rows through 2026-08-27 ($18,732.00 gross); 2026-08-28 franchise reporting remains unclosed.