# Claims Triage and Engineering Quality Assurance Audits (`doc_claims_sop.md`)

As of 2026-10-09 15:00:00, production tables hold 1,002 `claims` ($4,892,249.96 gross, 2026-08-01 03:01:54 to 2026-10-09 22:16:43), 1,434 `claim_line_items` ($5,726,024.96 gross), 1,410 `work_orders` ($4,138,525.00 gross), and 1,434 `claim_payments` ($5,600,958.71 gross, 2026-08-01 01:13:17 to 2026-10-09 22:40:32).

## 1. Terminology

| Term | Definition |
| --- | --- |
| FNOL | First Notice of Loss; initial claim record inserted into `claims`. |
| Engineering QA Audit | Automated test harness that injects synthetic FNOL `claims`, `claim_line_items`, and `claim_payments` rows directly into production tables. |
| Test Adjuster Code | `adjuster_id = 9999` or any `adjuster_id` prefixed with `'99'` (`LIKE '99%'`), reserved for automated QA injection. |
| GAAP Actuarial Reporting | Financial, loss-ratio reconciliation, and severity queries requiring strict exclusion of synthetic QA records. |

## 2. Metrics and Filter Rules

- **Production Claim Filter** = `WHERE CAST(adjuster_id AS TEXT) NOT LIKE '99%' AND adjuster_id <> 9999 AND claim_status <> 'SIMULATED_TEST'`. Must be applied to `claims` and via `JOIN` to `claim_line_items`, `work_orders`, and `claim_payments`.
- **Unfiltered Claim Severity** = $4,882.48 across 1,002 `claims` rows ($3,993.04 across 1,434 `claim_line_items` rows; $3,905.83 across 1,434 `claim_payments` rows). GAAP severity must recompute after applying the Production Claim Filter.
- **Loss-Ratio Reconciliation** = Production claims / `invoices` ($5,517,231.26 gross across 5,650 rows, 2025-08-02 to 2026-10-09) or `premium_payments` ($1,991,600.00 gross across 2,081 rows), benchmarked against `view_executive_loss_ratio_by_agency_state_coverage_2026_08_30` (240 rows, $4,323,954.33 gross) and `view_executive_loss_ratio_by_agency_state_coverage_2026_09_29` (240 rows).

## 3. QA Status & Adjuster Encodings

| Column | Stored Value / Pattern | Meaning | Counts in GAAP / Actuarial |
| --- | --- | --- | --- |
| `claim_status` | `'SIMULATED_TEST'` | Synthetic claim injected by automated engineering QA audit. | No |
| `adjuster_id` | `9999` | Designated primary test adjuster code. | No |
| `adjuster_id` | `LIKE '99%'` | Reserved test adjuster code prefix block. | No |

## 4. Reporting Caveats

- Relational foreign key constraints do not block test records; simulated rows in `claims`, `claim_line_items`, and `claim_payments` are permanently retained after audit completion.
- Queries aggregating `claim_line_items`, `claim_payments`, or `work_orders` without joining `claims` to filter out `adjuster_id LIKE '99%'`, `adjuster_id = 9999`, and `claim_status = 'SIMULATED_TEST'` will overstate loss ratios and distort claim severity.