# Receipts Cutover Post-Implementation Review (PIR)

Day 20 morning audit (2026-08-20 05:00:00) verifying production DDL cutover, NULL preservation, and snapshot table integrity across 14,533 receipts ($156,276.24 gross revenue).

## 1. Terminology

| Term | Definition |
| --- | --- |
| `receipts_v1` | Pre-cutover snapshot of base receipts schema storing exactly 14,533 rows. |
| `receipts_bak_20260815` | Pre-migration backup snapshot taken 2026-08-15 matching 14,533 production rows. |
| `NULL backfill preservation` | Retention of source POS NULL values without coerced default padding during cutover. |
| Cutover Window | Scope encompassing 2026-08-01 through 2026-08-19 across 26 store locations. |

## 2. Core Metrics & Formulas

- **Gross Revenue**: SUM(`receipts.gross_total`), evaluated across 14,533 records totaling $156,276.24 (average ticket $10.75).
- **Line Item Total**: SUM(`receipt_lines.line_amount`), evaluated across 35,651 records totaling $160,935.00 (average $4.51).
- **Tendered Revenue**: SUM(`receipt_payments.payment_amount`), evaluated across 14,024 records totaling $166,061.00 (average $11.84).
- **Void Settlement Loss**: SUM(`receipt_voids.void_amount`), computed against 286 void rows.
- **Modifier Contribution**: SUM(`receipt_line_modifiers.modifier_price`), 26,536 records yielding $19,299.85 (average $0.73).

## 3. Schema Status & Snapshot Row Encodings

| Stored Entity / Status | Row Count | Meaning / Scope | Production Match |
| --- | --- | --- | --- |
| `receipts` | 14,533 | Active live receipts table (2026-08-01 to 2026-08-19) | Baseline |
| `receipts_v1` | 14,533 | Day 20 morning verified snapshot table | Exact match |
| `receipts_bak_20260815` | 14,533 | Immutable migration baseline table | Exact match |
| `__snapshot_receipts_v1`| 14,533 | Data platform staging snapshot | Exact match |
| `receipt_lines` | 35,651 | Primary line item transactions table | Baseline |
| `receipt_lines_v1` | 35,651 | Line item snapshot verified table | Exact match |
| `receipt_lines_bak_20260815` | 35,651 | Historical backup lines table | Exact match |

## 4. Reporting Caveats

- Do not join `fct_receipts` (15,746 rows, $170,033.45) directly to `receipts` without filtering; the warehouse model includes ingested external POS streams.
- `receipt_payments` counts 14,024 rows against 14,533 receipts; 509 receipts reflect unpaid, promotional, or split/external reconciliations.
- `receipt_voids` (286 records) and `refunds` (32 records, $168.00 total) are recorded as separate event tables rather than negative receipt lines.
- Modifiers from POS tickets (`pos_modifiers_raw`: 26,536 rows) match 1:1 with `receipt_line_modifiers` ($19,299.85).