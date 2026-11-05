# SOP: Claims Triage and Engineering QA Audits (`doc_claims_sop.md`)

As of 2026-09-11 15:00:00, production tables hold 617 `claims` ($2,741,299.99 gross, $4,442.95 average; 2026-08-01 03:01:54 to 2026-09-11 21:27:14), 884 `claim_line_items` ($3,238,549.99 gross, $3,663.52 average), 873 `work_orders` ($2,638,550.00 gross, $3,022.39 average; 2026-08-01 02:44:58 to 2026-09-11 22:52:43), and 884 `claim_payments` ($3,163,962.49 gross, $3,579.14 average; 2026-08-01 01:13:17 to 2026-09-11 22:36:26).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Engineering QA Audit | Automated test suite that injects synthetic FNOL claims, line items, and payments directly into production tables. |
| Production Claim | Any `claims` record not tagged as an engineering test via `adjuster_id` or `claim_status`. |
| Unfiltered Gross | Raw table totals including retained QA audit rows (`claims`: $2,741,299.99; `claim_payments`: $3,163,962.49). |

## 2. Metric Filtering Rules

- **GAAP Incurred Loss & Severity** = Aggregations over `claims` and `claim_line_items` WHERE `CAST(adjuster_id AS TEXT) NOT LIKE '99%' AND adjuster_id != 9999 AND claim_status != 'SIMULATED_TEST'`.
- **GAAP Paid Loss** = Aggregations over `claim_payments` joined to `claims` WHERE `CAST(claims.adjuster_id AS TEXT) NOT LIKE '99%' AND claims.adjuster_id != 9999 AND claims.claim_status != 'SIMULATED_TEST'`.
- **Loss-Ratio Reconciliation** = GAAP Paid/Incurred Loss divided by earned premium from `invoices` (4,537 rows, $4,599,145.65 gross) or `premium_payments` (1,259 rows, $1,319,350.00 gross), excluding all QA test claims.

## 3. QA Audit Encodings

| Column | Stored Value / Pattern | Meaning | Counts in GAAP / Actuarial Reporting |
| --- | --- | --- | --- |
| `adjuster_id` | `9999` | Designated primary engineering QA test adjuster code. | No |
| `adjuster_id` | `LIKE '99%'` | Reserved prefix for automated QA test adjuster codes. | No |
| `claim_status` | `'SIMULATED_TEST'` | Synthetic FNOL claim injected by QA audit pipeline. | No |

## 4. Reporting Caveats

- Relational foreign keys do not block test records; simulated rows in `claims`, `claim_line_items`, and `claim_payments` are permanently retained after audit completion.
- Child tables (`claim_line_items`, `claim_payments`, `work_orders`) do not carry `adjuster_id` or `claim_status`; queries against them must join to `claims` to apply the QA exclusion filter.
- Pre-built views such as `view_executive_loss_ratio_by_agency_state_coverage_2026_08_30` (240 rows) must be verified against filtered base tables before actuarial sign-off.