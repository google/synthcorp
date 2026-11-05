# Store s08 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Handover | Operational crew transition logged at simulation timestamp 2026-08-01 15:30:00. |
| Register Session | Terminal shift record in `register_sessions` tied to store POS equipment. |
| Drawer Count | Physical midday till count recorded in `cash_drawer_counts`. |
| Tip Pool | Shift-aggregated gratuity collected in `tip_pools` for active floor crew. |

## 2. Bespoke Metrics

- **Cash Variance** = `cash_drawer_counts.actual_amount` − `cash_drawer_counts.expected_amount`. Target threshold is $0.00 prior to closing sessions.
- **Average Ticket** = SUM(`receipts.total_amount`) ÷ COUNT(`receipts.receipt_id`). Benchmark on 2026-08-01 is $9.32 across 793 system receipts ($7,389.32 gross amount).
- **Grinder Calibration Compliance** = `grinder_calibrations.setting_value`. Operational dial threshold requires settings between 20.0 and 35.0.
- **Tip Pool Store Average** = SUM(`tip_pools.total_amount`) ÷ COUNT(`tip_pools.pool_id`). System metric is $156.69 per store across 8 active pools ($1,253.49 total).

## 3. Register and Session Status Encodings

| Stored value | Meaning | Included in shift balance |
| --- | --- | --- |
| `OPEN` | Active register session currently processing customer receipts. | No |
| `CLOSED` | Completed session pending reconciliation review. | Yes |
| `RECONCILED` | Balanced session matched in `register_reconciliations` (18 records). | Yes |
| `VOIDED` | Cancelled transaction recorded in `receipt_voids` (16 records). | No |

## 4. Reporting Caveats

- Shift schedule coverage originates from `shift_templates` spanning opening hours 05:30 to 13:00, backed by 70 `time_punches` and 70 `break_records`.
- All POS and operational event timestamps are anchored to the `America/Los_Angeles` timezone.
- Midday shift handover does not settle cash to GL; physical bank settlement transactions post under date `2026-08-02` in `bank_transactions` ($6,058.16).
- Card clearing batches operate on daily batch cutoffs with 8 network settlements totaling $161.71 across 64 transactions in `cardproc_transactions`.