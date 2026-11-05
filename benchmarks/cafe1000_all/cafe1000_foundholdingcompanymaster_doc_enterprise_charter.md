# Roast & Ritual Holdings — Enterprise Master Data Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Company-owned store | 8 retail locations reporting direct point-of-sale line items. |
| Franchise partner store | 12 retail locations reporting daily summary figures under 10-year agreements. |
| Operational district | 6 geographic management units spanning North, Central, and South regions across 2 brands. |
| Planned property | Pipeline sites `bb01` through `bb06` held under active lease agreements for Bean Barn. |

## 2. Metric Formulas and Thresholds

- **Net Franchise Royalty** = (`gross_sales` × 0.06) − (`gross_sales` × 0.01 WHERE `prompt_payment_discount = true`).
- **Marketing Contribution** = `gross_sales` × 0.02; mandatory 2% contribution across all 12 franchise agreements.
- **Wholesale Order Net** = SUM(`unit_price` × `quantity` × (1 − `discount_pct`)); applies Net 30 terms across 40 accounts.
- **Average Property Commitment** = SUM(`amount`) ÷ COUNT(`properties`); fixed at $1,744.23 across 26 records ($45,350.00 total).

## 3. Status and Category Encodings

| Stored value | Meaning | Counts toward active stores |
| --- | --- | --- |
| `tier_1` | Wholesale tier 1; base pricing with 5% volume discount | No |
| `tier_2` | Wholesale tier 2; mid pricing with 10% volume discount | No |
| `tier_3` | Wholesale tier 3; preferred pricing with 15% volume discount | No |
| `bb01`–`bb06` | Planned Bean Barn property leases among the 26 lease agreements | No |

## 4. Reporting Caveats

- All 20 retail `stores` share the `America/Los_Angeles` operational timezone.
- All 12 `franchise_agreements` and `franchise_territories` have an execution window fixed at `2026-01-15`.
- The 26 `leases` span 4 `landlords` with agreement commencement dates ranging from `2025-01-01` to `2026-01-01`.
- The catalog contains 6 `roast_profiles` with profile development values strictly between 0.14 and 0.22.