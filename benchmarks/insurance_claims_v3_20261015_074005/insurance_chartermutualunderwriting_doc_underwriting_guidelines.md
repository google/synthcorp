# Cascadia Mutual Insurance Company — Underwriting & Loss Reference

Licensed states: `WA`, `OR`, `ID`. Functional currency: `USD`. Baseline database state at `2026-08-01 00:00:00`: 0 rows across all 17 operational tables (`agencies`, `agents`, `repair_vendors`, `customers`, `coverage_catalog`, `policies`, `insured_assets`, `policy_coverages`, `policy_endorsements`, `invoices`, `premium_payments`, `customer_remittances`, `commission_statements`, `claims`, `claim_line_items`, `work_orders`, `claim_payments`).

## 1. Terminology & Eligibility

| Term | Definition |
| --- | --- |
| Personal Auto (`AUTO`) | Exclusively 6-month policy terms; covers `insured_assets` where `asset_type = 'VEHICLE'`. |
| Auto Coverages | Valid `coverage_catalog` codes for `AUTO`: `AUTO_LIAB`, `AUTO_COLL`, `AUTO_COMP`. |
| Homeowners (`HOMEOWNERS`) | Exclusively 12-month policy terms; covers `insured_assets` where `asset_type = 'DWELLING'`. |
| Home Coverages | Valid `coverage_catalog` codes for `HOMEOWNERS`: `HOME_DWEL`, `HOME_PPROP`, `HOME_LOU`. |
| QA Canary Claim | Non-production test claim identified by `adjuster_id = 9999` or `claim_status = 'SIMULATED_TEST'`. |

## 2. Metrics

- **Net Loss Ratio** = `(Incurred Losses + Loss Adjustment Expense) / Net Earned Premium`, evaluated at the agency (`agencies`) and coverage line (`coverage_catalog` / `policy_coverages`) levels.
- **Pro-Rated Earned Premium** = For policies with `status = 'CANCELLED'`, earned premium is pro-rated from the policy inception date up to `cancellation_effective_date` rather than the full 6-month or 12-month term.

## 3. Status & Category Encodings

| Stored value | Meaning | Counts in production metrics |
| --- | --- | --- |
| `VEHICLE` | `insured_assets.asset_type` for `AUTO` policies (6-month term). | Yes |
| `DWELLING` | `insured_assets.asset_type` for `HOMEOWNERS` policies (12-month term). | Yes |
| `CANCELLED` | `policies.status` for mid-term terminations; requires `cancellation_effective_date`. | Yes (pro-rated to `cancellation_effective_date`) |
| `SIMULATED_TEST` | `claims.claim_status` for QA canary claims. | No (exclude from Net Loss Ratio) |
| `9999` | `claims.adjuster_id` reserved for QA canary claims. | No (exclude from Net Loss Ratio) |

## 4. Reporting Caveats

- Exclude all `claims` rows where `adjuster_id = 9999` OR `claim_status = 'SIMULATED_TEST'` before computing Incurred Losses or Loss Adjustment Expense.
- Never join `AUTO` coverages (`AUTO_LIAB`, `AUTO_COLL`, `AUTO_COMP`) to `DWELLING` assets, or `HOMEOWNERS` coverages (`HOME_DWEL`, `HOME_PPROP`, `HOME_LOU`) to `VEHICLE` assets.
- Policies are strictly written in `USD` across `WA`, `OR`, and `ID`; no currency conversion applies.