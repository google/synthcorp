# Head Office Customer Service Daily Digest — 2026-08-28

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Omni-channel conversational interactions logged in `zd_tickets` (757 rows). |
| Mirrored Ticket | Support case synchronized to core operations in `cs_tickets` (643 rows). |
| Self-Service Deflection | Ticket closed within 5 minutes without agent touch; omitted from `cs_tickets` (114 tickets). |
| Complaint Category | Standardized classification logged under `complaint_categories` (8 defined categories). |

## 2. Bespoke Metrics & Thresholds

- **First Response Average** = `AVG(first_response_minutes)` sourced from `int_ticket_sla` (472 rows); SLA target is ≤ 15 minutes.
- **Deflection Ratio** = (`COUNT(zd_tickets)` − `COUNT(cs_tickets)`) ÷ `COUNT(zd_tickets)`; 114 omitted from 757 total contacts (15.06%).
- **Goodwill Recovery Cost** = `SUM(amount)` from `goodwill_credits` (418 records, $4,250.00 total, average $10.17 per credit).
- **Refund Claim Value** = `SUM(amount)` from `refund_requests` (418 records, $5,108.00 total, average $12.22 per request).

## 3. Status and Entity Encodings

| Stored Value | Meaning | Counts Toward Agent SLA |
| --- | --- | --- |
| `zd_tickets` | Raw inbound customer conversations (757 rows, window 2026-08-01 08:36:54 to 2026-08-28 10:58:35). | No |
| `cs_tickets` | Actionable support cases allocated across 6 `cs_agents` (643 rows). | Yes |
| `cs_escalations` | Multi-tier escalated records tied directly to support tickets (643 rows). | Yes |
| `fct_cs_tickets` | Curated analytical tickets warehouse-ready for SLA tracking (451 rows). | Yes |

## 4. Reporting Caveats

- Exactly 114 HelpHub contacts were filtered out prior to `cs_tickets` replication due to sub-5-minute self-service closures.
- Analytical reporting via `fct_cs_tickets` (451 rows) and `int_ticket_sla` (472 rows) spans 2026-08-08 through 2026-08-27 and excludes day-of records for 2026-08-28.
- Every processed financial accommodation corresponds to paired rows: 418 in `refund_requests` and 418 in `goodwill_credits`.
- All 643 tickets in `cs_tickets` possess a corresponding record in `cs_escalations` (1:1 escalation ratio).