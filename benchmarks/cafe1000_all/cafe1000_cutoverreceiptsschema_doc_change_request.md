# Change Request CR-20260815-01: Receipts Cutover & DDL Schema Evolution

Pre-change frozen state across Days 1–19 (2026-08-01 through 2026-08-19): 14,533 receipts, $156,276.24 gross revenue, 35,651 receipt lines ($160,935.00), and 14,024 receipt payments ($166,061.00).

## 1. Terminology

| Term | Definition |
| --- | --- |
| CR-20260815-01 | Cutover change request adding `brand_code` (TEXT) and `tax_inclusive` (INTEGER NULL, no DEFAULT) to `receipts`. |
| Zero-Backfill Invariant | Historical Day 1–19 receipts remain unpopulated (`NULL`) for new DDL columns and must evaluate to Roast & Ritual (`RR`). |
| Frozen Snapshot | Static pre-change baseline tables capturing state through cutover window. |

## 2. Frozen Snapshots & Row Counts

Pre-change baseline tables preserved for audit and lineage verification:

| Snapshot Table | Preserved Row Count | Underlying Entity Domain |
| --- | --- | --- |
| `receipts_v1` / `receipts_bak_20260815` | 14,533 | POS store receipts |
| `receipt_lines_v1` / `receipt_lines_bak_20260815` | 35,651 | Individual receipt line items |
| `receipt_payments_v1` | 14,024 | Receipt tender settlement records |
| `loyalty_members_v1` | 880 | Registered loyalty member profiles |
| `menu_items_v1` | 16 | Core active menu catalogue items |
| `products_v1` | 40 | Retail and prepared products catalogue |
| `stores_v1` | 26 | Operating store locations |
| `employees_v1` | 112 | System employee records |

## 3. Brand & Tax Encodings

| Stored Column | Stored Value | Evaluated Business Meaning | Reporting Attribution |
| --- | --- | --- | --- |
| `brand_code` | `NULL` | Historical Day 1–19 receipt (Pre-CR cutover) | Roast & Ritual (`RR`) |
| `brand_code` | `'RR'` | Explicit Roast & Ritual retail receipt | Roast & Ritual (`RR`) |
| `brand_code` | `'BB'` | Explicit Brown Butter retail receipt | Brown Butter (`BB`) |
| `tax_inclusive` | `NULL` | Pre-cutover tax mode (historical Day 1–19) | Tax exclusive (legacy POS) |
| `tax_inclusive` | `1` | Tax-inclusive pricing | Gross price contains tax |
| `tax_inclusive` | `0` | Tax-exclusive pricing | Tax calculated at checkout |

## 4. Reporting Caveats

- Queries calculating brand-level gross receipts must use `COALESCE(brand_code, 'RR')` to prevent omitting 14,533 historical Day 1–19 receipts.
- DDL additions on `receipts` enforce no default value; write pipelines must explicitly pass `tax_inclusive` or leave as `NULL`.
- `__snapshot_receipt_lines_v1` contains 11,646 rows, representing an interim stage distinct from full frozen baseline `receipt_lines_v1` (35,651 rows).
- Total system receipts count stands at 14,533 in `receipts` (15,746 in `fct_receipts` across integrated staging).