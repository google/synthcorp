# Store s01 Opening and Closing Checklist Reference

## 1. Operational Terminology

| Term | Definition |
| --- | --- |
| Z-Report | Final POS end-of-day register closure report; 81 generated for store s01. |
| Drawer Count | Physical cash verification logged in `cash_drawer_counts` against `register_sessions`. |
| Sanitation Check | Food safety and cleaning verification entry recorded in `sanitation_checks`. |
| Task Template | Standard shift checklist definition stored in `store_task_templates` (12 active templates). |

## 2. Settlement & Sanitation Metrics

- **POS Ticket Average** = SUM(`pos_s01_tickets.amount`) ÷ COUNT(`ticket_id`). Store s01 baseline is $11.71 across 3,475 tickets ($40,707.42 gross).
- **Tender-to-Ticket Ratio** = SUM(`pos_s01_tenders.amount`) ÷ SUM(`pos_s01_tickets.amount`). Store s01 tenders total $43,359.41 across 3,376 records.
- **Drawer Variance** = `cash_drawer_counts.counted_amount` − `expected_amount`. Monitored in `int_cash_variances` (network net -$32.00 across 360 entries).
- **Sanitation Cadence** = COUNT(`sanitation_checks.check_id`) per business day. Enterprise total is 448 checks from 2026-08-01 to 2026-08-28.

## 3. Register & Reconciliation Encodings

| Stored Value | Meaning | Counts Toward Settlement |
| --- | --- | --- |
| `Z_CLOSED` | Session balanced and closed via POS Z-report. | Yes |
| `RECON_BAL` | Zero discrepancy between drawer count and session tenders. | Yes |
| `SYNC_ERR` | POS sync failure; logged in `pos_sync_errors` (13 system instances). | No |
| `UNRECON` | Open or unverified session lacking drawer reconciliation. | No |

## 4. Reporting Caveats

- `store_tasks` and `store_task_completions` contain 0 rows; task compliance must be inferred from `pos_s01_z_reports` and `sanitation_checks`.
- Store s01 operates on `America/Los_Angeles` time; shift templates run between 05:30 opening and 13:00 closing windows.
- POS s01 Z-reports cover 2026-08-01 through 2026-08-27 (81 rows); activity on 2026-08-28 relies on unbatched tickets.
- Do not match card processor settlements directly to ticket counts; 224 batches in `cardproc_batches` reconcile at the merchant level.