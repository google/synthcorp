# Bean Barn Inc. — Master Data Room Index

## Terminology

| Term | Definition |
| --- | --- |
| Real Estate Lease | Property agreement recorded in `leases` (26 rows) across 26 `properties` and 4 `landlords`. |
| Franchise Agreement | Franchise contract in `franchise_agreements` (12 rows) covering 12 `franchisees` and 12 `franchise_territories`. |
| Commercial Contract | Operational agreement in `contracts` (40 rows) with 40 `contract_parties` and 40 `contract_clauses`. |
| Intercompany Agreement | Documented intra-entity covenant in `intercompany_agreements` (2 rows) spanning 4 `legal_entities`. |
| Regulatory Permit | Operating authorization captured in `permits_licenses` (16 rows), all dated 2026-01-01. |

## Bespoke Metric Formulas

- **Total Insured Coverage** = SUM(`insurance_policies.amount`) = $22,500,000.00 across 6 policies (average coverage $3,750,000.00).
- **Property Portfolio Value** = SUM(`properties.amount`) = $45,350.00 across 26 parcels (average valuation $1,744.23).
- **Scheduled Loan Obligations** = SUM(`loan_schedules.amount`) = $15,000.00 across 2 repayment entries maturing on 2026-08-31.
- **Accrued Franchise Royalty Base** = SUM(`franchise_royalty_summary.amount`) = $125,040.00 across 24 summary records (average $5,210.00).

## Reporting Caveats

- `tax_filings`, `tax_filing_lines`, `sales_tax_remittances`, and `business_licenses` contain 0 rows; tax due diligence relies solely on `tax_jurisdictions` (5 rows) and `tax_rates` (4 rows).
- Legal matter records are empty: `legal_matters`, `legal_matter_events`, `contract_renewals`, and `trademarks` contain 0 rows.
- Lease subsidiary schedules are unpopulated: `lease_terms`, `lease_payments`, `cam_charges`, `lease_options`, and `lease_renewals` contain 0 rows despite 26 rows in `leases`.
- All 12 rows in `franchise_agreements` share the execution date 2026-01-15; `franchise_fee_schedules`, `franchise_audits`, and `franchise_renewals` contain 0 rows.