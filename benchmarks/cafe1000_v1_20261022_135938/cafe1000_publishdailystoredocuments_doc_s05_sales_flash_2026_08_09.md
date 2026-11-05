# Store s05 Daily Sales Flash Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| ZREL Net Sales | Net revenue extracted directly from closed POS Z-reports for finalized shifts. |
| Void Count | Total count of voided line items and cancelled tickets prior to register closure. |
| Daily Sales Flash | Preliminary intra-day and day-close revenue aggregation across stores 1 through 8. |
| Register Reconciliation | End-of-day audit comparing `pos_z_reports` totals against physical `cash_drawer_counts`. |

## 2. Bespoke Metric Formulas

- **ZREL Net Sales** = SUM(`net_amount`) FROM `pos_s05_z_reports` WHERE `status_code = 'ZREL'`; evaluates to $864.76 for Store 5 on the flash reporting date.
- **Void Count** = COUNT(`void_id`) FROM `pos_voids_raw` WHERE `store_id = 5`; recorded as 0 across all 8 reporting stores in the daily flash snapshot.
- **Register Discrepancy Threshold** = ABS(SUM(`tender_total`) − SUM(`drawer_actual`)) > $5.00 FROM `register_reconciliations`; flags shift for manual audit.
- **Store Flash Variance Ratio** = (`zrel_net_sales` − `expected_sales`) ÷ `expected_sales` using `daily_sales_summary`; triggers escalation if variance exceeds ±0.05.

## 3. Status Encodings

| Stored value | Meaning | Counts toward flash net sales |
| --- | --- | --- |
| `ZREL` | Z-Report Released: finalized register batch sales | Yes |
| `RECON` | Reconciled: drawer count matched to register session | Yes |
| `OPEN` | Active register session: unposted drawer | No |
| `VOID` | Cancelled line or ticket; excluded from net sales | No |

## 4. Reporting Caveats

- Store 5 daily flash net sales of $864.76 reflects only closed sessions from `pos_s05_z_reports` (16 total historical Z-reports).
- All 8 active stores reported `void_count = 0` in the flash view, though raw operational void history contains 117 records in `pos_voids_raw`.
- Flash reporting excludes offline mobile or external delivery partner settlements (`dd_orders`, `ue_orders`) until batch settlement feeds execute.
- Shifts spanning across midnight America/Los_Angeles post entirely to the operational business date assigned at drawer opening.