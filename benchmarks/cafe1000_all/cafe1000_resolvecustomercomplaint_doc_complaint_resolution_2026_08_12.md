# Customer Complaint Resolution & Service Recovery Reference

Operational state as of 2026-08-12 11:00:00 across 20 store locations.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Root Cause Assessment | Classification of a complaint into one of 8 `complaint_categories`. |
| Service Recovery | Concession logged in `goodwill_credits` (174 rows) or `refund_requests` (174 rows). |
| Settled Refund | Completed register payout in `refunds` (24 rows, $104.00 total, $4.33 mean). |
| Ticket Escalation | Customer support issue routed to agent queues via `cs_escalations` (268 rows). |

## 2. Metric Formulas & Recovery Thresholds

- **Complaint Escalation Rate** = COUNT(`cs_escalations.escalation_id`) ÷ COUNT(`cs_tickets.ticket_id`); current baseline is 1.0 (268 escalations across 268 tickets).
- **Service Recovery Variance** = SUM(`refund_requests.amount`) − SUM(`refunds.amount`); evaluates $1,912.00 unfulfilled store-level recovery gap ($2,016.00 requested vs $104.00 issued).
- **Goodwill Recovery Cost** = SUM(`goodwill_credits.amount`) grouped by `store_id`; measures non-cash compensations ($1,787.50 total).
- **Third-Party Dispute Impact** = SUM(`dd_adjustments.amount`) + SUM(`ue_disputes.amount`); total delivery margin deduction is -$104.70 (-$58.00 DoorDash, -$46.70 UberEats).

## 3. Status Encodings

| Stored value | Meaning | Counts as Valid Recovery |
| --- | --- | --- |
| `refund_requests` | Store-level requested refund (174 records, $2,016.00). | Pending POS settlement |
| `goodwill_credits` | Customer concession balance (174 records, $1,787.50). | Yes |
| `refunds` | Processed register refund (24 records, avg $4.33 ticket). | Yes |
| `incident_reports` | Store operational safety incident (25 records logged). | No (Operational only) |

## 4. Reporting Caveats

- `refund_requests` (174 rows) cannot be joined 1:1 to `refunds` (24 rows); register payouts settle in batches, leaving $1,912.00 unsettled at simulation time.
- `zd_tickets` spans 2026-08-01 08:36:54 to 2026-08-12 10:58:58; do not pull tickets beyond 11:00:00.
- DoorDash adjustments (`dd_adjustments`, 41 rows) and UberEats disputes (`ue_disputes`, 34 rows) reside outside `cs_tickets` and require separate channel aggregation.
- 12 franchise operations manage local logs independently; central `cs_tickets` only audits company-operated stores.