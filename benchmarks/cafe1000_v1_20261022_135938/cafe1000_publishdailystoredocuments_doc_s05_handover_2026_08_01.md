# Store s05 Shift Handover Reference Note

Simulation snapshot as of 2026-08-01 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal shift operational run recorded in `register_sessions`, balanced by `cash_drawer_counts`. |
| Shift Assignment | Staff scheduled period in `shift_assignments` matched 1:1 against `time_punches` and `break_records`. |
| Tip Pool | Collective gratuities tracked in `tip_pools` generated during operational trading. |
| Store Partition | Dedicated per-store table group (`pos_s05_*`) reserved for store-specific extracts. |

## 2. Metric Formulas

- **Gross Sales** = SUM(`receipts.amount`); network volume is 793 receipts totaling $7,389.32 (average ticket $9.32).
- **Settled Revenue** = SUM(`receipt_payments.amount`); network volume is 761 payments totaling $7,854.30 (average payment $10.32).
- **Shift Labor Coverage** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); current execution is 1.0 (70 punches / 70 assignments, with 70 break records).
- **Tip Pool Realization** = SUM(`tip_pools.amount`); network total is $1,253.49 across 8 records (average $156.69).
- **Void Volume** = COUNT(`receipt_voids.void_id`); current system total is 16 voids.

## 3. Reporting Caveats

- Isolated store tables `pos_s05_tickets`, `pos_s05_ticket_items`, `pos_s05_tenders`, and `pos_s05_z_reports` contain 0 rows; analysts must query enterprise tables `receipts` and `receipt_payments`.
- Midday register state includes exactly 18 `register_sessions`, 18 `cash_drawer_counts`, and 18 `register_reconciliations`; table `refunds` contains 0 rows.
- Shift schedules originate from `shift_templates` spanning 05:30 to 13:00; exactly 1 record is logged in `time_off_requests`.
- Bank transaction deposit clearing is dated 2026-08-02 with 1 transaction for $6,058.16, not 2026-08-01.