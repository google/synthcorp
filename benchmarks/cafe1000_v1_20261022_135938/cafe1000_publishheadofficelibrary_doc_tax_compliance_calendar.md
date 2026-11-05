# Tax Compliance Calendar & Remittance Rules

## Terminology

| Term | Definition |
| --- | --- |
| Municipal Sales Tax | Tax collected across 4 active `tax_jurisdictions` applied to store POS receipts. |
| Franchise Remittance | Quarterly estimated statutory tax/royalty obligation across 12 `franchisees`. |
| Payroll Withholding | Tax withheld from 112 employees across active `pay_periods` cycles. |
| Statutory Entity | One of 3 `legal_entities` registered as the reporting entity for municipal filings. |

## Filing Formulas & Calculation Rules

- **Municipal Sales Tax Due** = SUM(`tax_amount`) aggregated per jurisdiction via `tax_rates`; due on the 20th calendar day following month-end.
- **Estimated Franchise Remittance** = quarterly agreement fee baseline derived from `franchise_agreements` (effective 2026-01-15); due on the 15th following quarter close.
- **Payroll Withholding Remittance** = SUM(`payroll_lines.tax_withholding`) per scheduled pay period window (`pay_periods.start_date` to `pay_periods.end_date`); remitted within 3 business days of pay period completion.

## Compliance Status Encodings

| Stored value | Meaning | Counts toward compliance |
| --- | --- | --- |
| `FILED` | Return submitted and remittance confirmed by taxing authority. | Yes |
| `PENDING` | Scheduled or drafted filing awaiting bank settlement. | No |
| `OVERDUE` | Filing past due date without completed settlement. | No |
| `EXEMPT` | Non-taxable jurisdiction or zero-liability filing acknowledged. | Yes |

## Reporting Caveats

- As of 2026-08-01 05:00:00, `tax_filings`, `tax_filing_lines`, and `sales_tax_remittances` contain 0 records; baseline rates are established across 4 `tax_rates` effective 2026-08-01 02:00:00.
- All 20 operating `stores` are located in `America/Los_Angeles`; filing cutoff times evaluate against Pacific Standard/Daylight Time regardless of head office location.
- Active payroll remittance applies to 2 pay periods spanning 2026-08-17 through 2026-08-31 across 112 employees; earlier periods must be retrieved from external payroll archives.
- The 12 active `franchise_agreements` were all executed on 2026-01-15; quarterly estimated franchise returns run on calendar quarter boundaries (Q1 ending 03-31, Q2 ending 06-30, Q3 ending 09-30, Q4 ending 12-31).