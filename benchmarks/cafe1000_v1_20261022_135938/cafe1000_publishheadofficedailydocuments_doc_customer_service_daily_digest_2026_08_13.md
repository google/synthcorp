# Head Office Customer Service Daily Digest — 2026-08-13 16:00:00

## Terminology

| Term | Definition |
| --- | --- |
| HelpHub Conversation | Inbound customer interaction recorded in `zd_tickets` (340 total rows). |
| Mirrored CS Ticket | Triage-ready support record propagated to `cs_tickets` (288 total rows). |
| Self-Service Closure | Inbound HelpHub session resolved under 5 minutes without agent triage (52 deflected). |
| Complaint Category | One of 8 standard classification buckets tracked in `complaint_categories`. |

## Bespoke Metric Formulas and SLA Targets

- **First-Response Minute Average** = AVG(`first_response_minutes`) calculated from `zd_tickets` across 6 `cs_agents`; evaluated against targets in `zd_sla_policies` (2 active policies).
- **Sub-5 Deflection Ratio** = (COUNT(`zd_tickets.id`) − COUNT(`cs_tickets.id`)) ÷ COUNT(`zd_tickets.id`) reading total HelpHub volume (52 ÷ 340 = 15.29%).
- **Escalation Frequency** = COUNT(`cs_escalations.id`) ÷ COUNT(`cs_tickets.id`) (288 escalations across 288 mirrored tickets = 100%).
- **Goodwill-to-Refund Variance** = SUM(`goodwill_credits.amount`) − SUM(`refund_requests.amount`) ($1,895.00 − $2,178.50 = -$283.50 across 187 matched records).

## Status and Category Encodings

| Stored Value | Meaning | Counts Toward Core CS Volume |
| --- | --- | --- |
| `DEFLECTED` | Sub-5-minute self-service session; filtered out before `cs_tickets`. (52 rows) | No |
| `ESCALATED` | Mirrored ticket flagged for tier-2 review in `cs_escalations`. (288 rows) | Yes |
| `RATED` | Ticket closed with customer feedback logged in `zd_satisfaction_ratings`. (239 rows) | Yes |
| `CREDITED` | Concession granted in `goodwill_credits` (187 rows, avg $10.13). | Yes |

## Reporting Caveats

- Inbound HelpHub ingestion in `zd_tickets` runs from `2026-08-01 08:36:54` to `2026-08-13 10:58:59`; tickets after 10:58:59 are unmirrored at digest time.
- Exactly 52 inbound interactions are excluded from `cs_tickets` due to the sub-5-minute self-service filter rule (340 `zd_tickets` vs 288 `cs_tickets`).
- Downstream mart table `fct_cs_tickets` contains 117 records covering historical dates `20260808` to `20260812` and omits same-day operational data.
- All 187 `refund_requests` generated matching `goodwill_credits` entries, but goodwill value is capped below requested amounts ($1,895.00 granted vs $2,178.50 requested).