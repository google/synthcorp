# Monthly Commission Reconciliation & Executive Loss-Ratio Summary

Snapshot `2026-11-28 18:00:00`: 40 independent agencies, 120 agents across `WA`, `OR`, and `ID`; 6,738 `policies` (`2025-08-02` to `2026-11-28`), 948 `commission_statements` rows, and 1,686 `claims`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Statement Grain | One `commission_statements` row per (`agent_id`, `statement_month`, `line_of_business`). |
| Flat Cancellation | Policy with `status = 'CANCELLED'` where `cancellation_effective_date` is within `settlement_grace_days = 15` days of `effective_date`; incurs 100% commission clawback. |
| Pro-Rated Cancellation | Policy cancelled > 15 days after `effective_date`; incurs pro-rated unearned premium chargeback. |
| QA Canary Claim | Non-production test record where `adjuster_id = 9999` or `claim_status = 'SIMULATED_TEST'`. |

## 2. Metrics & Commission Formulas

- **Standard Commission Rate (`avg_commission_rate`)**: `0.10` (10%) for `AUTO` (6-month terms); `0.12` (12%) for `HOMEOWNERS` (12-month terms).
- **Total Commission Payout**: `SUM(total_commission_payout)` = `net_collected_premium * avg_commission_rate`. Across 948 `commission_statements` rows (`2026-08` to `2026-11`), cumulative payout is `$-17,455.64` (average `$-18.41`/row) due to clawbacks.
- **Monthly Commission Summary Views**: `view_monthly_commission_summary_2026_11_28` (320 rows, 80 rows per `statement_month` across `2026-08`, `2026-09`, `2026-10`, `2026-11`). In `2026-08`, 80 rows totaled `$-27,538.84` (`$-344.24` avg).
- **Executive Loss Ratio (`loss_ratio`)**: `ROUND(incurred_loss_and_lae / total_coverage_premium, 4)` per agency, state, and coverage in `view_executive_loss_ratio_by_agency_state_coverage_2026_11_28` (240 rows: 40 agencies × 6 coverages).

## 3. Encodings & Catalog

| Stored Value | Meaning | Counts in Production Metrics |
| --- | --- | --- |
| `AUTO_COLL`, `AUTO_COMP`, `AUTO_LIAB` | `AUTO` coverages in `coverage_catalog` (6 total rows). | Yes (`0.10` commission rate) |
| `HOME_DWEL`, `HOME_LOU`, `HOME_PPROP` | `HOMEOWNERS` coverages in `coverage_catalog`. | Yes (`0.12` commission rate) |
| `CANCELLED` | Policy status triggering clawback (≤ 15 days) or pro-rated chargeback (> 15 days). | Yes (reduces `net_collected_premium`) |
| `SIMULATED_TEST` | `claim_status` for QA canary claims (or `adjuster_id = 9999`). | No (excluded from `incurred_loss_and_lae`) |

## 4. Reporting Caveats

- Exclude QA canary claims (`adjuster_id = 9999` or `claim_status = 'SIMULATED_TEST'`) before aggregating `incurred_loss_and_lae`; raw `claims` has 1,686 rows (`$7,675,474.95`) and `claim_line_items` has 2,434 rows (`$9,016,524.95`).
- `Treasure Valley Assurance Group` is assigned to two distinct Idaho codes (`AGY-ID-107`, `agency_id = 7` and `AGY-ID-134`, `agency_id = 34`), and `Cascade Crest Insurance Group` spans `OR` (`AGY-OR-136`, `agency_id = 36`) and `WA` (`AGY-WA-103`, `agency_id = 3`); always group by `agency_code` or `agency_id`, never `agency_name`.
- `reconciled_agents` in `view_monthly_commission_summary_2026_11_28` reflects active producers for that specific (`agency_code`, `statement_month`, `line_of_business`) and can be lower than the agency's total agent headcount.