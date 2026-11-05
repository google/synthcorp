# Weekly Operations Review — 2026-08-01 to 2026-08-07

## 1. Terminology

| Term | Definition |
| --- | --- |
| Counter Receipt | A finalized transaction in `receipts` tagged `ZREL` (1,523 of 1,596 total rows). |
| Register Session | One shift drawer window in `register_sessions` across 2 `registers` (14 sessions total). |
| Reconciliation | End-of-session verification in `register_reconciliations` paired 1:1 with `cash_drawer_counts` (14 rows each). |
| Filter Maintenance | Scheduled cartridge replacement in `water_filter_changes` for the espresso machine and ice machine (2 rows on 2026-08-07). |

## 2. Metrics & Formulas

- **Weekly Net Sales** = `$19,636.40` across 1,523 `ZREL` receipts (`weekly_store_sales_summary.net_sales`), composed of `$13,807.00` across 3,240 `receipt_lines`, `$1,445.25` across 2,384 `receipt_line_modifiers`, and online/catering/other adjustments, excluding `$1,669.74` in `tax_collected`.
- **Total Settled Tender** = `$21,306.14` across 1,522 `receipt_payments` (`$19,636.40` `net_sales` + `$1,669.74` `tax_collected`, average ticket `$14.00`).
- **Inventory Variance Cost** = `-$13,526.66` (`total_variance_cost`) aggregated across 40 `weekly_inventory_variance` rows on 2026-08-07.
- **AP Settlement** = 14 `ap_payments` totaling `$7,552.78` (average `$539.48`) posted on 2026-08-07, matching 14 `supplier_invoices` (63 `supplier_invoice_lines`).
- **Equipment & Feedback Quotas** = 2 `water_filter_changes` (espresso machine and ice machine) and 6 `survey_responses` from 1 active survey in `customer_surveys` on 2026-08-07.

## 3. Receipt Status Encodings

| Stored Value | Meaning | Counts Toward Net Sales |
| --- | --- | --- |
| `ZREL` | Released and finalized counter/store receipt (1,523 rows; tracked daily in `v_member_zrel_count_view_2026_08_01` through `08_07`). | Yes |
| Voided (`receipt_voids`) | Cancelled receipt recorded in `receipt_voids` (29 rows; tracked in `v_void_count_view_*`). | No |
| Other / Non-`ZREL` | Unreleased or non-counter receipts (44 remaining rows out of 1,596 `receipts`). | No |

## 4. Reporting Caveats

- Raw `receipts` gross volume is 1,596 rows totaling `$19,975.39` (average `$12.52`), which overstates official `ZREL` `net_sales` (`$19,636.40` across 1,523 receipts).
- `receipt_payments` has 1,522 rows (`$21,306.14`) against 1,523 `ZREL` receipts because 1 receipt was fully covered by a non-payment redemption (`reward_redemptions` has 22 rows; `promotion_redemptions` has 484 rows).
- `refunds` contains 1 row for `$3.00` and is tracked separately from `receipt_voids` (29 rows).
- `bank_transactions` (8 rows, `$24,339.35`) spans `2026-08-02` to `2026-08-08`, extending one day past the `2026-08-07` close.