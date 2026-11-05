# Head Office Customer Service Daily Digest — 2026-08-06

## Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Inbound customer conversation logged in `zd_tickets` (159 total rows). |
| Mirrored Ticket | Omni-channel case synchronized into core support as `cs_tickets` (134 total rows). |
| Self-Service Deflection | Session resolved and closed in under 5 minutes; excluded from `cs_tickets`. |
| Escalation Case | Tiered handling record logged in `cs_escalations` (134 total rows). |

## Bespoke Metric Formulas & Thresholds

- **Self-Service Deflection Rate** = (`COUNT(zd_tickets.id)` − `COUNT(cs_tickets.id)`) ÷ `COUNT(zd_tickets.id)`. Exactly 25 of 159 tickets (15.72%) filtered out below the 5-minute threshold.
- **First Response Time SLA Compliance** = `zd_tickets.first_response_time_minutes` evaluated against thresholds in `zd_sla_policies` (2 active policies).
- **Goodwill Issuance Ratio** = `COUNT(goodwill_credits.id)` ÷ `COUNT(refund_requests.id)`. Ground truth tracks 87 credits ($907.50, avg $10.43) against 87 refund requests ($1,001.00, avg $11.51).
- **Escalation Rate** = `COUNT(cs_escalations.id)` ÷ `COUNT(cs_tickets.id)`. 100% of mirrored tickets (134 of 134) logged escalations across 6 `cs_agents`.

## Status Code and Category Encodings

| Stored Value | Meaning | Counts in cs_tickets |
| --- | --- | --- |
| `sub_5min_closed` | Self-service resolution in `zd_tickets` (< 5 min); deflected. 25 tickets. | No |
| `mirrored_active` | Ingested case distributed across 8 `complaint_categories`. 134 tickets. | Yes |
| `cs_escalated` | Transferred to Tier-2 support via `cs_escalations`. 134 cases. | Yes |
| `cs_rated` | Resolution evaluated in `zd_satisfaction_ratings`. 112 ratings. | Yes |

## Reporting Caveats

- Operating window spans `2026-08-01 08:36:54` to `2026-08-06 10:59:12`; records past the 16:00:00 digest run are uncaptured.
- `cs_ticket_messages` and `cs_ticket_tags` have 0 rows; conversational audit requires joining `zd_ticket_comments` (159 rows).
- 25 inbound HelpHub interactions resolved within 5 minutes do not post rows to `cs_tickets` or `cs_escalations`.
- Concession volume is strictly 1:1 paired: 87 refund requests and 87 goodwill credits totaling $1,908.50.