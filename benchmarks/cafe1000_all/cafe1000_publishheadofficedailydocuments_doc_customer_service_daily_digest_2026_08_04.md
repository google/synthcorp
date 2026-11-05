# Head Office Customer Service Daily Digest (2026-08-04 16:00:00)

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Omnichannel customer conversation recorded in `zd_tickets` (103 rows). |
| Mirrored Ticket | Inbound conversation synced to operational customer service in `cs_tickets` (87 rows). |
| Self-Service Deflection | HelpHub ticket closed within 5 minutes without agent routing; excluded from `cs_tickets` (16 tickets). |
| Escalation Record | Operational tracking row in `cs_escalations` associated with mirrored tickets (87 rows). |

## 2. Metric Formulas and Thresholds

- **Deflection Ratio** = (`COUNT(zd_tickets.id)` − `COUNT(cs_tickets.ticket_id)`) ÷ `COUNT(zd_tickets.id)`. Current state: (103 − 87) ÷ 103 = 15.53% (16 deflected).
- **First-Response Time (FRT)** = Initial agent timestamp minus ticket creation timestamp from `zd_ticket_comments` against rules in `zd_sla_policies` (2 active policies).
- **Refund Approval Amount** = SUM(`refund_requests.amount`). Current total: $715.00 across 57 requests (average $12.54 per request).
- **Goodwill Credit Amount** = SUM(`goodwill_credits.amount`). Current total: $615.00 across 57 credits (average $10.79 per credit).

## 3. Status and Category Encodings

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `zd_tickets` | Total HelpHub raw conversational volume (103 records). | Pre-filter only |
| `cs_tickets` | Mirrored tickets routed to 6 agents across 8 `complaint_categories`. | Yes (87 tickets) |
| `< 5 min closure` | Sub-5-minute self-service resolution filtered out of mirrored sync. | No (16 filtered) |
| `cs_escalations` | Incident escalation record mapped to mirrored cs ticket volume. | Yes (87 records) |

## 4. Reporting Caveats

- Inbound conversation timestamps in `zd_tickets` span 2026-08-01 08:36:54 to 2026-08-04 10:59:46; reporting cut-off is 2026-08-04 16:00:00.
- Exactly 16 tickets are omitted from `cs_tickets` due to sub-5-minute self-service deflection (103 `zd_tickets` vs. 87 `cs_tickets`).
- Tables `cs_ticket_messages` and `cs_ticket_tags` have 0 rows; comment audit trails must be queried from `zd_ticket_comments` (103 rows).
- Customer satisfaction surveys contain 73 ratings in `zd_satisfaction_ratings`, while internal table `cs_satisfaction_ratings` contains 0 rows.