# Customer Migration Reference — doc_cafe1000_customer_migration_memo.md

## 1. Terminology

| Term | Definition |
| --- | --- |
| Survivor Account | Primary retained customer master record in `int_customers_unified`. |
| Merged Account | Duplicate customer account linked via `bb_tbl_customer_merge_map`. |
| Point Conversion Ratio | Multiplier (0.5) applied to convert legacy points into target loyalty balances. |
| Non-Spend Ledger Entry | Point balance adjustments posted to `loyalty_point_ledger` without a matching register receipt payment. |

## 2. Bespoke Metrics and Formulas

- **Merge Rate** = COUNT(DISTINCT `merged_customer_id`) ÷ COUNT(`customer_id`) from `bb_tbl_customer`; target threshold is exactly 0.12.
- **Converted Loyalty Points** = `bb_tbl_customer_points.points` × 0.5; maps directly into `loyalty_point_ledger.points_delta`.
- **Deduplication Match Rate** = COUNT(`bb_customer_dedupe_decisions.decision_id`) ÷ COUNT(`bb_customer_dedupe_candidates.candidate_id`); processed across 120 candidate pairs.

## 3. Status and Entry Encodings

| Stored value | Meaning | Counts toward active membership |
| --- | --- | --- |
| `ACTIVE` | Operational unified profile in `dim_customer`. | Yes |
| `MERGED` | Subsumed profile directed to survivor via merge mapping. | No |
| `ZREL` | Legacy member release staging record awaiting sync. | No |
| `MIGRATION_CONV` | Non-spend point conversion transaction (0.5 ratio). | Yes |

## 4. Final Reconciliation Counts

| Entity / Table | Record Count | Reconciliation Scope |
| --- | --- | --- |
| `bb_tbl_customer` | 2,400 | Legacy source customer records |
| `web_customers` | 1,200 | Digital eCommerce customer records |
| `int_customers_unified` | 3,200 | De-duplicated customer golden records |
| `bb_customer_dedupe_candidates` | 120 | Flagged potential duplicate pairs |
| `bb_tbl_customer_merge_map` | 100 | Executed merge mapping records |
| `loyalty_members` | 880 | Target active loyalty members |
| `bb_tbl_customer_points` | 3,914 | Source point ledger entries |
| `loyalty_point_ledger` | 8,765 | Unified target point ledger entries |

## 5. Reporting Caveats

- Converted legacy point entries carry type `MIGRATION_CONV` and must not be joined to `receipt_payments`.
- Deduplication processed 120 candidates in `bb_customer_dedupe_decisions`, yielding exactly 100 merged rows in `bb_tbl_customer_merge_map`.
- The 0.5 point conversion ratio applies exclusively to legacy balances from `bb_tbl_customer_points`.
- `dim_customer` contains 800 dimension records; analysts querying unified volume must reference `int_customers_unified` (3,200 rows).