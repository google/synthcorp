# Executive Scorecard Commentary - Week Ending 2026-08-21 18:00:00

## 1. Enterprise Terminology

| Term | Definition |
| --- | --- |
| Net Sales | POS register transaction totals excluding `tax_collected` and net of discounts. |
| Store Network | Total active physical operating estate tracked across `stores` (26 units) and `properties` (26 leases). |
| Franchise Network | Contracted operator network comprising 12 `franchisees` across 12 `franchise_territories`. |
| Wholesale Billing | Commercial roastery sales documented via `wholesale_invoices` (197 invoices, $59,100.00 gross). |

## 2. Bespoke Metric Formulas & Thresholds

- **Weekly Net Sales** = SUM(`net_sales`) from scorecard aggregations; weekly run rate increased from $47,685.81 (Wk 2026-08-01) to $60,665.80 (Wk 2026-08-08) and reached $66,034.35 (Wk 2026-08-15).
- **Average Spend per Receipt** = SUM(`net_sales`) ÷ SUM(`receipt_count`); rose from $9.28 (Wk 1) to $11.84 (Wk 2) to $12.46 in Wk 3 (5,299 receipts).
- **Effective Tax Rate** = `tax_collected` ÷ `net_sales`; benchmarked at exactly 8.50% ($5,614.02 tax on $66,034.35 net sales for Wk 2026-08-15..2026-08-21).
- **Franchise Royalty Yield** = SUM(`franchise_daily_sales_reports.gross_revenue`) across 240 reports; totaled $13,976.00 averaging $58.23/day per franchise unit.

## 3. Status and Entity Encodings

| Stored value | Meaning | Counts toward enterprise totals |
| --- | --- | --- |
| `ZREL` | Validated member profile status in `loyalty_members` (880 total members). | Yes |
| `ACTIVE` | Executed commercial lease record in `leases` (26 total commitments). | Yes |
| `POSTED` | Ledger lines balanced in `journal_lines` (336 lines, $189,211.50). | Yes |
| `VOID` | Cancelled order in `receipt_voids` (316 records) or `refund_requests` (316 requests). | No |

## 4. Reporting Caveats

- Scorecard reflects data captured up to the simulation freeze at 2026-08-21 17:00:00; final Friday evening receipts post in the subsequent run.
- Franchise daily sales reporting spans 2026-08-01 through 2026-08-20 (240 report rows); 2026-08-21 franchise tallies remain pending reconciliation.
- Wholesale invoice revenue ($59,100.00 across 197 orders) and retail POS receipts ($178,032.88 across 16,112 receipts) originate from separate subledgers.
- Budget baseline in `budget_lines` stands at $40,000.00 across 4 lines; general ledger budget vs actual variance references `fin_mart_budget_vs_actual` ($2,160,000.00 across 216 records).