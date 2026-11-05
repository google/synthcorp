# Claims Triage and Engineering Quality Assurance Audits — Operational Reference

As of 2026-09-25 15:00:00: `claims` (792 rows, $3,672,399.98 gross, 2026-08-01 03:01:54 to 2026-09-25 20:26:22), `claim_line_items` (1,137 rows, $4,320,374.98 gross), `claim_payments` (1,137 rows, $4,223,178.73 gross, 2026-08-01 01:13:17 to 2026-09-25 20:12:38), and `work_orders` (1,121 rows, $3,320,375.00 gross, 2026-08-01 02:44:58 to 2026-09-25 22:37:32).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Simulated FNOL | Automated engineering QA audit records injected directly into production `claims`, `claim_line_items`, and `claim_payments`. |
| Test Adjuster | Designated QA adjuster codes (`adjuster_id = 9999` or `CAST(adjuster_id AS TEXT) LIKE '99%'`). |
| Unfiltered Gross | Raw table totals including QA rows: $3,672,399.98 across 792 `claims` ($4,636.87 average). |
| GAAP Actuarial Base | Production claims strictly excluding Test Adjuster and simulated status rows. |

## 2. Metrics & Filtering Rules

- **GAAP Qualifying Claims Predicate** = `WHERE NOT (CAST(adjuster_id AS TEXT) LIKE '99%' OR adjuster_id = 9999 OR claim_status = 'SIMULATED_TEST')`.
- **Loss-Ratio Reconciliation** = Must apply the GAAP Qualifying Claims Predicate to `claims` before joining to `claim_line_items` ($3,799.80 raw average ticket) or `claim_payments` ($3,714.32 raw average ticket) against `invoices` (5,084 rows, $5,057,261.81 gross) or `premium_payments` (1,655 rows, $1,635,618.75 gross).
- **Severity Analytics** = Computed per qualifying claim or line item strictly after excluding QA records from the parent `claims` table.

## 3. Status and Adjuster Encodings

| Column | Stored value / Pattern | Meaning | Counts in GAAP / Loss-Ratio / Severity |
| --- | --- | --- | --- |
| `adjuster_id` | `9999` | Designated engineering QA test adjuster code. | No |
| `adjuster_id` | `'99%'` | Prefixed engineering QA test adjuster codes. | No |
| `claim_status` | `'SIMULATED_TEST'` | Automated QA audit injection tag. | No |

## 4. Reporting Caveats

- Relational constraints do not filter test records, and injected rows are permanently retained in production tables after audit completion.
- Child rows in `claim_line_items` (1,137 rows) and `claim_payments` (1,137 rows) inherit QA status from their parent `claims` row; always join to `claims` and apply the exclusion predicate.
- Pre-aggregated views such as `view_executive_loss_ratio_by_agency_state_coverage_2026_08_30` (240 rows, $4,323,954.33 gross, $18,016.48 average) must be reconciled against filtered base tables.