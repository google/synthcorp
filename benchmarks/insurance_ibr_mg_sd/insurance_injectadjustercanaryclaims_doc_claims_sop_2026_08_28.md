# Claims Triage and Engineering QA Audit — Operational Reference

As of `2026-08-28 15:00:00`, production tables hold `425` `claims` (`$1,834,800.00` gross), `619` `claim_line_items` (`$2,167,925.00` gross), `612` `work_orders` (`$1,752,925.00` gross), and `619` `claim_payments` (`$2,117,956.25` gross) across `3,804` `policies`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Simulated FNOL | Automated engineering QA audit record injected directly into production `claims`, `claim_line_items`, and `claim_payments` tables. |
| Test Adjuster | Designated engineering QA adjuster code `9999` or any `adjuster_id` prefixed with `'99'`. |
| Unfiltered Table Gross | Raw sum of table amounts prior to excluding engineering QA test records. |

## 2. Metrics and Exclusion Formulas

- **GAAP Reportable Claims Filter**: All GAAP actuarial reporting, loss-ratio reconciliations, and severity analytics queries must apply `WHERE NOT (CAST(adjuster_id AS TEXT) LIKE '99%' OR adjuster_id = 9999 OR claim_status = 'SIMULATED_TEST')`.
- **Unfiltered Claim Severity**: `AVG` claim amount across all `425` rows in `claims` (`2026-08-01 03:01:54` to `2026-08-28 21:22:03`) is `$4,317.18` (`$1,834,800.00` gross).
- **Unfiltered Line Item Average**: `AVG` across `619` rows in `claim_line_items` is `$3,502.30` (`$2,167,925.00` gross).
- **Unfiltered Payment Average**: `AVG` across `619` rows in `claim_payments` (`2026-08-01 01:13:17` to `2026-08-28 22:42:40`) is `$3,421.58` (`$2,117,956.25` gross).

## 3. QA Encodings and Identifiers

| Stored value | Column / Location | Meaning | Counts toward GAAP / Actuarial |
| --- | --- | --- | --- |
| `9999` | `claims.adjuster_id` | Primary designated engineering QA test adjuster code. | No |
| `'99%'` | `claims.adjuster_id` | Any adjuster code prefixed with `'99'`; reserved for QA audits. | No |
| `'SIMULATED_TEST'` | `claims.claim_status` | Automated QA audit status tag. | No |

## 4. Reporting Caveats

- Relational constraints do not filter test records, and QA rows are permanently retained in production after audit completion.
- Child rows in `claim_line_items` (`619` rows), `claim_payments` (`619` rows), and `work_orders` (`612` rows, `$1,752,925.00` gross, `$2,864.26` average, `2026-08-01 02:44:58` to `2026-08-28 22:37:21`) inherit QA status from their parent row in `claims`; join to `claims` and apply the exclusion predicate before aggregating child tables.
- When computing loss ratios against `invoices` (`4,023` rows, `$4,167,442.11` gross, `2025-08-02` to `2026-08-28`) or `premium_payments` (`843` rows, `$968,412.50` gross, `2026-08-01 11:00:17` to `2026-08-28 11:54:56`), failing to strip QA claims inflates incurred and paid losses.