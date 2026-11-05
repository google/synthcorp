# Claims Triage and Engineering QA Audit — Operational Reference

Simulation state as of `2026-08-14 15:00:00`: 222 `claims` rows (`2026-08-01 03:01:54` to `2026-08-14 18:47:59`), 312 `claim_line_items`, 312 `work_orders`, and 312 `claim_payments`.

## 1. Terminology

| Term | Definition |
| --- | --- |
| FNOL | First Notice of Loss; creates one parent row in `claims`. |
| QA Audit Record | Simulated claim, line item, or payment injected directly into production tables by automated engineering QA audits. |
| Production Claim | A live policyholder claim excluding QA audit records; used for GAAP actuarial reporting, loss-ratio reconciliations, and severity analytics. |

## 2. Metrics & Exclusion Rules

- **Production Claim Filter** = `NOT (CAST(adjuster_id AS TEXT) LIKE '99%' OR adjuster_id = 9999 OR claim_status = 'SIMULATED_TEST')`. Apply to `claims` and join to downstream tables (`claim_line_items`, `work_orders`, `claim_payments`).
- **Unfiltered `claims` Gross Amount** = $703,750.00 across 222 rows (average $3,170.05).
- **Unfiltered `claim_line_items` & `work_orders` Gross Amount** = $871,700.00 across 312 rows each (average $2,793.91).
- **Unfiltered `claim_payments` Gross Amount** = $846,507.50 across 312 rows (average $2,713.17).

## 3. QA Encodings & Identifiers

| Column | Stored Value / Pattern | Meaning | Counts in GAAP / Actuarial Reporting |
| --- | --- | --- | --- |
| `adjuster_id` | `9999` | Designated engineering test adjuster code. | No |
| `adjuster_id` | `LIKE '99%'` | Adjuster codes prefixed with `99` reserved for automated QA. | No |
| `claim_status` | `'SIMULATED_TEST'` | Explicit status tag for simulated FNOL claims. | No |

## 4. Reporting Caveats

- Relational constraints do not filter test records, and QA audit rows are permanently retained in production tables after audit completion.
- Child tables (`claim_line_items`, `work_orders`, `claim_payments`) must be joined to `claims` to apply the `adjuster_id` and `claim_status` exclusion criteria before aggregating severity or loss-ratio metrics.
- Unfiltered table totals ($703,750.00 in `claims`, $846,507.50 in `claim_payments`) include injected test data and will overstate loss ratios against `invoices` ($3,753,495.00 across 3,507 rows) and `premium_payments` ($499,525.00 across 418 rows).
- Post-snapshot timestamps exist in `claims` (up to `2026-08-14 18:47:59`), `work_orders` (`2026-08-14 21:01:06`), and `claim_payments` (`2026-08-14 22:46:56`).