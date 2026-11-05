# Auditor Extract Compliance Packages Reference — July 2026

## 1. Terminology

| Term | Definition |
| --- | --- |
| `ext_tax_remittance_july` | Single-row external auditor extract summarizing July 2026 tax remittances across 5 tax jurisdictions and 4 tax rates. |
| `ext_royalty_statements_july` | July compliance extract containing 12 statements corresponding to the 12 franchise agreements and franchisees. |
| `ext_bank_recon_july` | Formal July bank reconciliation extract validating bank transaction settlements against pos tender controls. |
| `tmp_royalty_recalc_july` | Temporary staging table with 12 records storing July royalty recalculation adjustments. |

## 2. Bespoke Metrics & Validation Formulas

- **Reconciled Bank Cash** = SUM(`amount`) in `ext_bank_recon_july`; equals exactly $61,618.45, validating against 5,884 records in `fct_tenders_2026_07`.
- **Franchise Royalty Obligation** = SUM(`gross_amount`) in `ext_royalty_statements_july`; evaluates to $0.00 across 12 statements with an average ticket of $0.00.
- **Jurisdiction Remittance Completeness** = COUNT(`jurisdiction_id`) in `tax_jurisdictions` mapped to `ext_tax_remittance_july`; threshold requires coverage of all 5 jurisdictions.

## 3. Extract Encodings & Audit Inclusion

| Stored extract table | Stored rows | Gross amount | Counts for July compliance package |
| --- | --- | --- | --- |
| `ext_tax_remittance_july` | 1 | Unstated | Yes |
| `ext_royalty_statements_july` | 12 | $0.00 | Yes |
| `ext_bank_recon_july` | 1 | $61,618.45 | Yes |
| `tmp_royalty_recalc_july` | 12 | $0.00 | No |

## 4. Reporting Caveats

- `ext_bank_recon_july` contains exactly 1 row totaling $61,618.45, matching the $61,618.45 reported across 5,884 tenders in `fct_tenders_2026_07`.
- `ext_royalty_statements_july` contains 12 statement rows with $0.00 gross revenue, matching the 12 rows in both `franchisees` and `royalty_statements`.
- `ext_tax_remittance_july` stores 1 consolidation record; raw filing tables `tax_filings` and `sales_tax_remittances` contain 0 rows.
- Staging table `tmp_royalty_recalc_july` (12 rows, $0.00) is an internal audit recalculation artifact and must not be presented as a finalized compliance package.