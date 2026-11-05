# Store s07 Shift Handover Reference

Operating context for store s07 as of 2026-08-20 15:30:00 (America/Los_Angeles).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Midday Handover | Shift transition window between morning open (`05:30`) and afternoon shift (`13:00`). |
| Register Session | Active drawer assignment recorded in `register_sessions` and tied to `cash_drawer_counts`. |
| Z-Report | Final end-of-day register closure report stored in `pos_s07_z_reports`. |
| Tender Audit | Comparison between gross sales tickets and tender receipts recorded in `pos_s07_tenders`. |

## 2. Bespoke Metrics & Thresholds

- **Average Ticket Value** = SUM(`gross_amount`) ÷ COUNT(`ticket_id`) from `pos_s07_tickets`; store s07 baseline is $10.66 ($17,037.96 across 1,599 tickets).
- **Item Price Average** = SUM(`item_amount`) ÷ COUNT(`item_id`) from `pos_s07_ticket_items`; store s07 baseline is $4.52 ($17,521.70 across 3,877 lines).
- **Tender-to-Ticket Ratio** = COUNT(`tender_id`) ÷ COUNT(`ticket_id`); store s07 runs at 0.9637 (1,541 tenders for 1,599 tickets, gross tenders $18,133.52).
- **Drawer Variance Threshold** = `actual_amount` − `expected_amount` in `register_reconciliations`; variances exceeding ±$5.00 require manager override before shift sign-off.

## 3. Register & Session Encodings

| Stored value | Meaning | Counts toward shift sales |
| --- | --- | --- |
| `CLOSED` | Session balanced and closed with a Z-report entry. | Yes |
| `OPEN` | Active midday session without reconciled drawer balance. | Interim only |
| `VOID` | Cancelled transaction recorded in `receipt_voids` (network total 302 rows). | No |

## 4. Reporting Caveats

- Shift handover summaries on 2026-08-20 include live midday transactions up to 15:30:00; `pos_s07_z_reports` only contains settled reports through 2026-08-19 (38 total reports).
- Gross tender revenue ($18,133.52 across 1,541 records) exceeds ticket totals ($17,037.96) due to recorded tips and split tenders.
- Shift assignments and time punches follow templates starting at `05:30` and `13:00` under the America/Los_Angeles timezone.
- POS sync failures (`pos_sync_errors`: 9 rows system-wide) delay receipt consolidation from raw POS tables to `stg_pos_tickets`.