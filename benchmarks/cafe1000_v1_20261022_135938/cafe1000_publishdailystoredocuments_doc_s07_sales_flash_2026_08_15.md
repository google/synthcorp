# Store s07 Daily Sales Flash & Reconciliation Reference

## Terminology

| Term | Definition |
| --- | --- |
| ZREL | Released net sales total parsed from POS register Z-reports. |
| Daily Sales Flash | Preliminary intra-day and day-close snapshot across operating units (stores 1–8). |
| Void Count | Sum of cancelled transactions recorded in POS raw logs prior to reconciliation. |
| Register Reconciliation | End-of-day register balance matching tender receipts to drawer settlement counts. |

## Metrics & Formulas

- **ZREL Net Sales** = SUM(`net_amount`) from register Z-reports (`pos_s07_z_reports`). Store 7 flash stands at $464.78.
- **Store Flash Void Count** = COUNT(`void_id`) from `receipt_voids` / `pos_voids_raw`; currently 0 across all flash stores.
- **Flash Fleet Total** = SUM(`zrel_net_sales`) across active store units (stores 1–8), totaling $8,601.63.
- **Store 7 Gross-to-Net Variance** = POS tickets gross (`pos_s07_tickets`: $12,480.40 across 1,189 tickets) minus recorded tenders ($13,304.42 across 1,148 lines).

## Status Encodings

| Stored value | Meaning | Counts toward net sales |
| --- | --- | --- |
| `ZREL` | Finalized register net sales extracted from closed Z-reports. | Yes |
| `VOID` | Cancelled order line in `pos_voids_raw` (198 rows) or `receipt_voids` (225 rows). | No |
| `REFUND` | Line refund transaction in `refunds` (24 rows, $104.00 total). | Deducted |
| `RECON` | Fully reconciled drawer count in `register_reconciliations` (270 rows). | Yes |

## Reporting Caveats

- Store 7 flash sales of $464.78 represent single-day flash reporting, while `pos_s07_z_reports` contains 28 cumulative runs through 2026-08-14.
- Flash reporting shows `void_count = 0` for all 8 stores, even though warehouse history logs 225 total receipt voids.
- Time window for register reconciliations spans 2026-08-01 through 2026-08-15 across 270 sessions.
- Do not reconcile Store 7 flash totals against delivery aggregations; DoorDash and UberEats reconcile separately under external weekly settlement batches.