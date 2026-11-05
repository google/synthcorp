# Monthly Commission Reconciliation & Executive Loss-Ratio Summary

As of `2026-09-29 18:00:00`, across 40 `agencies` and 120 `agents` in `WA`, `OR`, and `ID`: 4,786 `policies` (`2025-08-02` to `2026-10-02`), 471 `commission_statements` (totaling `$-4,464.84`), and 856 `claims`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Statement Grain | One `commission_statements` row per (`agent_id`, `statement_month`, `line_of_business`). |
| Flat Cancellation | Policy where `status = 'CANCELLED'` and `cancellation_effective_date` is within `settlement_grace_days = 15` days of `effective_date`. |
| Pro-Rated Cancellation | Policy cancelled > 15 days after `effective_date`; incurs pro-rated unearned premium chargeback. |
| QA Canary Claim | Non-production test claim identified by `adjuster_id = 9999` or `claim_status = 'SIMULATED_TEST'`. |

## 2. Metrics & Formulas

- **Commission Payout** = `net_collected_premium` × `avg_commission_rate`, recorded as `total_commission_payout`.
- **Flat-Cancel Clawback**: 100% commission clawback applied when `cancellation_effective_date` − `effective_date` ≤ 15 days (`settlement_grace_days = 15`).
- **Loss Ratio** = `incurred_loss_and_lae` ÷ `total_coverage_premium` (stored as `loss_ratio` across the 240 rows of `view_executive_loss_ratio_by_agency_state_coverage_2026_09_29`).
- **2026-08 Commission Rollup**: `view_monthly_commission_summary_2026_08_30` (80 rows) posted `$-27,538.84` total commission payout (`$-344.24` average); `view_monthly_commission_summary_2026_09_29` holds 160 rows across `2026-08` and `2026-09`.

## 3. Encodings & Rates

| Stored value | Column / Domain | Meaning | Counts in Production |
| --- | --- | --- | --- |
| `AUTO` | `line_of_business` | 6-month policy term; `0.10` (10%) standard commission (`AUTO_COLL`, `AUTO_COMP`, `AUTO_LIAB`). | Yes |
| `HOMEOWNERS` | `line_of_business` | 12-month policy term; `0.12` (12%) standard commission (`HOME_DWEL`, `HOME_LOU`, `HOME_PPROP`). | Yes |
| `CANCELLED` | `policies.status` | Terminated policy; triggers 100% clawback if ≤ 15 days, else pro-rated chargeback. | Yes |
| `SIMULATED_TEST` | `claim_status` | QA canary test claim. | No |
| `9999` | `adjuster_id` | QA canary test adjuster. | No |

## 4. Reporting Caveats

- Filter out `adjuster_id = 9999` and `claim_status = 'SIMULATED_TEST'` when querying `claims` (856 rows, `$4,410,899.96`) or `claim_line_items` (1,222 rows, `$5,110,549.96`) to match the executive loss-ratio views.
- `agency_name` is not unique across `agencies`: `'Treasure Valley Assurance Group'` is shared by `AGY-ID-107` (`agency_id = 7`) and `AGY-ID-134` (`agency_id = 34`), and `'Cascade Crest Insurance Group'` is shared by `AGY-WA-103` (`agency_id = 3`) and `AGY-OR-136` (`agency_id = 36`). Always group by `agency_code` or `agency_id`.
- `reconciled_agents` in `view_monthly_commission_summary_2026_09_29` is reported per (`agency_code`, `statement_month`, `line_of_business`); do not sum `reconciled_agents` across `line_of_business` to count distinct agency headcount.