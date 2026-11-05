# Monthly Commission Reconciliation & Executive Loss-Ratio Summary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Statement Grain | One `commission_statements` row per (`agent_id`, `statement_month`, `line_of_business`). |
| Flat Cancellation | A policy with `status = 'CANCELLED'` where `cancellation_effective_date` is within `settlement_grace_days = 15` days of `effective_date`. |
| Pro-Rated Cancellation | A policy with `status = 'CANCELLED'` where `cancellation_effective_date` occurs > 15 days after `effective_date`. |
| QA Canary Claim | A claim record where `adjuster_id = 9999` or `claim_status = 'SIMULATED_TEST'`. |

## 2. Metrics & Accounting Rules

- **Standard Commission Rate (`avg_commission_rate`)**: `0.10` (10%) for `line_of_business = 'AUTO'` (6-month terms) and `0.12` (12%) for `line_of_business = 'HOMEOWNERS'` (12-month terms).
- **Commission Clawback & Chargeback**: Flat cancellations (within 15 days) incur a 100% commission clawback. Cancellations after 15 days incur a pro-rated unearned premium chargeback.
- **Total Commission Payout**: `SUM(net_collected_premium * avg_commission_rate)` per agency, `statement_month`, and `line_of_business`. Across 710 `commission_statements` rows, cumulative payout is `$-7,330.17` (average `$-10.32`).
- **Executive Loss Ratio**: `incurred_loss_and_lae / total_coverage_premium`, evaluated across 240 agency-state-coverage combinations (40 agencies across `ID`, `OR`, and `WA` × 6 `coverage_code` values).

## 3. Encodings & Exclusions

| Field | Stored Value | Meaning | Counts in Production Metrics |
| --- | --- | --- | --- |
| `line_of_business` | `AUTO` | 6-month auto policies (`AUTO_COLL`, `AUTO_COMP`, `AUTO_LIAB`); 10% commission. | Yes |
| `line_of_business` | `HOMEOWNERS` | 12-month home policies (`HOME_DWEL`, `HOME_LOU`, `HOME_PPROP`); 12% commission. | Yes |
| `status` | `CANCELLED` | Cancelled policy; 100% clawback if ≤ 15 days from `effective_date`, else pro-rated. | Yes |
| `claim_status` | `SIMULATED_TEST` | QA canary test claim. | No (exclude from loss ratio) |
| `adjuster_id` | `9999` | QA canary adjuster assignment. | No (exclude from loss ratio) |

## 4. Reporting Caveats

- **Cumulative Commission Views**: `view_monthly_commission_summary_2026_08_30` has 80 rows (`2026-08`, net payout `$-27,538.84`), `view_monthly_commission_summary_2026_09_29` has 160 rows (`2026-08` to `2026-09`), and `view_monthly_commission_summary_2026_10_29` has 240 rows (`2026-08` to `2026-10`). Always filter by `statement_month` when querying single-month performance.
- **Duplicate Agency Names**: `agency_name` is not unique across states or within a state (`Treasure Valley Assurance Group` is assigned to both `AGY-ID-107` and `AGY-ID-134`; `Cascade Crest Insurance Group` is assigned to `AGY-OR-136` and `AGY-WA-103`). Group by `agency_code` or `agency_id`.
- **Unreconciled Agent Lines**: Total `agents` is 120, but `reconciled_agents` per (`agency_code`, `statement_month`) can differ between `AUTO` and `HOMEOWNERS` (e.g., `AGY-WA-114` in `2026-10` has 5 `AUTO` and 4 `HOMEOWNERS` reconciled agents).