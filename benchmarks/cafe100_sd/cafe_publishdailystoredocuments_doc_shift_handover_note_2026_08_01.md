# Shift Handover Note — 2026-08-01 15:30:00

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational window in `register_sessions` (`2026-08-01 05:30:00` to `2026-08-01 14:00:00`). |
| Drawer Reconciliation | Audit in `register_reconciliations` and `cash_drawer_counts` comparing expected cash to counted cash. |
| ZREL Receipt | Finalized, settled transaction in `receipts` included in recognized sales (224 rows on `2026-08-01`). |
| ZVOID Receipt | Cancelled transaction in `receipts` logged with a corresponding entry in `receipt_voids` (7 rows). |

## 2. Metrics & Formulas

- **Over/Short (`over_short`)** = `cash_counted - cash_expected`. Register 1 (`opened_by_employee_id = 6`): `$428.26 - $427.76 = $0.50`. Register 2 (`opened_by_employee_id = 13`): `$103.85 - $103.35 = $0.50`.
- **Recognized Total Amount (`zrel_total_amount`)** = `zrel_net_sales + zrel_tax_amount` (`$3,004.18 + $255.40 = $3,259.58` across 224 ZREL receipts), matching total `receipt_payments` gross amount (`$3,259.58` across 223 payment rows).
- **Line Item Composition** = `receipt_lines` ($2,150.00 across 493 rows) + `receipt_line_modifiers` ($233.20 across 384 rows).
- **Tip Pool Rounding** = `tip_pools` total ($410.77, 1 row) distributes to `tip_allocations` ($410.76 across 4 rows, $102.69 average); the $0.01 remainder stays unallocated.

## 3. Receipt Status Encodings

| Stored Value | Meaning | Counts Toward Revenue |
| --- | --- | --- |
| `ZREL` | Released / settled receipt (224 receipts; `$3,004.18` net, `$255.40` tax). | Yes |
| `ZVOID` | Voided receipt (7 receipts; matched to 7 rows in `receipt_voids`). | No |
| Unsettled / Other | Remaining 6 rows in `receipts` (237 total rows minus 224 `ZREL` and 7 `ZVOID`). | No |

## 4. Opening Crew Handover & Reporting Caveats

- **Receipt Table Discrepancy**: `receipts` holds 237 rows ($3,090.70 gross, $13.04 average), which includes non-ZREL records and excludes tax. Always filter for `ZREL` (224 rows) when reconciling to `daily_sales_summary` (2 rows, one per register) or `receipt_payments` ($3,259.58).
- **Gift Card Activity**: `gift_card_transactions` (71 rows, $2,275.86 across 60 `gift_cards`) includes reloads and redemptions; exclude reloads from net sales.
- **Equipment & Stock**: 2 `grinder_calibrations` logged between `27.5` and `30.0`, 8 `temperature_readings`, 2 `sanitation_checks`, and 5 `waste_log` rows. 2 `purchase_orders` ($1,111.80) and 2 `goods_receipts` (9 lines) matched to 2 `supplier_invoices` ($1,056.51).
- **Settlement Lag**: `card_settlements` shows $68.06 on `2026-08-01`, while `bank_transactions` posts $2,549.47 on `2026-08-02`.