# Monthly Commission Reconciliation & Executive Loss-Ratio Summary

Statement month `2026-08` (as of `2026-08-30 18:00:00`) across 40 agencies and 120 agents in `WA`, `OR`, and `ID`: 240 `commission_statements` rows (`$-27,538.84` net payout), 3,868 `policies`, 11,698 `policy_coverages`, and 458 `claims`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Statement Grain | One `commission_statements` row per (`agent_id`, `statement_month`, `line_of_business`). Total 240 rows; rolls up to 80 rows in `view_monthly_commission_summary_2026_08_30`. |
| Flat Cancellation | Policy with `status = 'CANCELLED'` where `cancellation_effective_date` is within `settlement_grace_days = 15` days of `effective_date`. |
| Mid-Term Cancellation | Policy with `status = 'CANCELLED'` where `cancellation_effective_date` is > 15 days after `effective_date`. |
| Canary Claim | QA test record with `adjuster_id = 9999` or `claim_status = 'SIMULATED_TEST'`. |

## 2. Metrics & Commission Formulas

- **Standard Commission Rate (`avg_commission_rate`)**: `0.10` (10%) for `AUTO` (6-month terms) and `0.12` (12%) for `HOMEOWNERS` (12-month terms).
- **Flat-Cancellation Clawback**: 100% commission clawback (`total_commission_payout` reversed in full) when `cancellation_effective_date - effective_date <= 15` days.
- **Unearned Premium Chargeback**: Pro-rated commission chargeback on unearned premium when `cancellation_effective_date - effective_date > 15` days.
- **Total Commission Payout (`total_commission_payout`)**: `ROUND(net_collected_premium * avg_commission_rate, 2)`. In `2026-08`, `AUTO` totaled `$-55,677.96` (`$-556,779.13` `net_collected_premium`) and `HOMEOWNERS` totaled `$28,139.12` (`$234,492.75` `net_collected_premium`).
- **Executive Loss Ratio (`loss_ratio`)**: `ROUND(incurred_loss_and_lae / total_coverage_premium, 4)` across 240 rows in `view_executive_loss_ratio_by_agency_state_coverage_2026_08_30`.

## 3. Status & Coverage Encodings

| Stored value | Meaning | Counts in Production Metrics |
| --- | --- | --- |
| `AUTO_COLL`, `AUTO_COMP`, `AUTO_LIAB` | `AUTO` coverages in `coverage_catalog` (6 total codes). | Yes (10% commission) |
| `HOME_DWEL`, `HOME_LOU`, `HOME_PPROP` | `HOMEOWNERS` coverages in `coverage_catalog`. | Yes (12% commission) |
| `CANCELLED` | Cancelled policy in `policies`. | Triggers 100% clawback (<= 15 days) or pro-rata chargeback (> 15 days) |
| `SIMULATED_TEST` | QA `claim_status` (or `adjuster_id = 9999`). | No — excluded from `incurred_loss_and_lae` and `loss_ratio` |

## 4. Reporting Caveats

- Two distinct agencies share `agency_name = 'Treasure Valley Assurance Group'` in `ID` (`AGY-ID-107` and `AGY-ID-134`), and two share `'Cascade Crest Insurance Group'` across states (`AGY-OR-136` and `AGY-WA-103`); always group by `agency_code` or `agency_id`.
- `AGY-WA-108` is stored with a lowercase initial as `'commencement Bay Insurance Brokerage'`; use case-insensitive matching or `agency_code`.
- All 40 agencies recorded negative `net_collected_premium` for `AUTO` in `2026-08` due to flat-cancellation clawbacks and chargebacks exceeding cash collections.