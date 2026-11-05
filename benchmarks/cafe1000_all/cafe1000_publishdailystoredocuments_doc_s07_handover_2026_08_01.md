# Store s07 Shift Handover Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS drawer cycle in `register_sessions` mapped to a physical device in `pos_terminal_configs`. |
| Cash Drawer Count | Physical till verification audit recorded in `cash_drawer_counts`. |
| Shift Assignment | Staff scheduled coverage entry in `shift_assignments` tied to `shift_templates` (earliest 05:30, latest 13:00). |
| Reconciliation | Balancing record in `register_reconciliations` matching register receipts against tenders. |

## 2. Metric Formulas

- **Average Ticket Value** = SUM(`receipts.gross_amount`) ÷ COUNT(`receipts.id`); network simulation baseline is $9.32 across 793 tickets ($7,389.32 total).
- **Average Payment Value** = SUM(`receipt_payments.amount`) ÷ COUNT(`receipt_payments.id`); baseline is $10.32 across 761 rows ($7,854.30 total).
- **Grinder Calibration Range** = Setting reading in `grinder_calibrations`; bound between 20.0 and 35.0 across 16 logged calibrations.
- **Tip Pool Yield** = SUM(`tip_pools.amount`) ÷ COUNT(`tip_pools.id`); baseline is $156.69 per pool across 8 tip pools ($1,253.49 total).

## 3. Register & Staffing Baselines

| Stored Entity | Total Records | Operational Window / Scope |
| --- | --- | --- |
| `registers` / `register_sessions` | 18 rows | 2026-08-01 active store tills |
| `cash_drawer_counts` | 18 rows | 2026-08-01 midday/shift counts |
| `register_reconciliations` | 18 rows | 2026-08-01 session balancing |
| `shift_assignments` / `time_punches` | 70 rows | 2026-08-01 coverage entries |
| `break_records` | 70 rows | 2026-08-01 completed breaks |

## 4. Reporting Caveats

- As of 2026-08-01 15:30:00, `refunds` has 0 rows; midday reversals are recorded exclusively in `receipt_voids` (16 rows).
- Total `receipt_payments` (761 rows) is less than total `receipts` (793 rows), flagged via `view_unpaid_receipt_count_2026_08_01`.
- `shift_templates` (9 rows) span 05:30 to 13:00; mid-afternoon coverage transitions rely on `time_punches` (70 rows) rather than standard morning templates.
- Card processor logs (`cardproc_batches`) total 8 batches ($4,000.00), while internal store `card_settlements` reflect 8 batches totaling $161.71.