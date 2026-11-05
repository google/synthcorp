# Customer Complaint Resolution & Service Recovery Reference

Operational snapshot through 2026-08-04 11:00:00 across 20 store locations (`stores`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Root Cause Category | Classification stored in `complaint_categories` (8 defined categories). |
| Support Ticket | Customer issue logged in `cs_tickets` (87 rows) handled by 6 `cs_agents`. |
| Escalation Event | High-priority investigation recorded in `cs_escalations` (87 rows). |
| POS Refund | Immediate register reversal in `refunds` (8 rows, total $24.00, average $3.00). |
| Service Recovery Credit | Non-POS remediation logged in `goodwill_credits` (57 rows, total $615.00). |

## 2. Bespoke Metric Formulas & Thresholds

- **Standard Store Recovery Amount** = AVG(`refunds.amount`) = $3.00 across 8 processed register refund events.
- **Support Escalation Rate** = COUNT(`cs_escalations.id`) / COUNT(`cs_tickets.id`) = 87 / 87 (1.00 or 100%).
- **Goodwill Recovery Value** = SUM(`goodwill_credits.amount`) = $615.00 across 57 issued recovery credits (average $10.79 per credit).
- **Online Refund Claim Rate** = SUM(`refund_requests.amount`) = $715.00 across 57 requests (average $12.54 per claim).

## 3. Status Code and Category Encodings

| Stored Value | Meaning | Counts as Settled POS Refund |
| --- | --- | --- |
| `refunds` | Register cash/tender reversal ($3.00 average, 8 records). | Yes |
| `refund_requests` | Formal CS customer compensation ticket (57 records). | No |
| `goodwill_credits` | Customer appeasement store credit issued (57 records). | No |
| `incident_reports` | Store-level operational health or physical event (8 records). | No |

## 4. Reporting Caveats

- In-store register refunds (`refunds`) are fixed at exactly $3.00 per incident across the 8 logged instances.
- CS tickets (`cs_tickets`) match escalations (`cs_escalations`) 1:1 at 87 rows; all tickets triggered an escalation entry.
- External delivery platform adjustments logged 16 DoorDash disputes (`dd_adjustments`, -$24.35) and 9 UberEats disputes (`ue_disputes`, -$15.25), separate from in-store POS refunds.
- Third-party Zendesk customer service interactions (`zd_tickets`) contain 103 tickets and 73 satisfaction ratings (`zd_satisfaction_ratings`), distinct from internal POS tickets.