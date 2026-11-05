# Customer Service Daily Digest — Omni-Channel Performance (2026-08-09 16:00:00)

Omni-channel digest comparing 231 inbound HelpHub conversations (`zd_tickets`, 2026-08-01 08:36:54 to 2026-08-09 10:49:11) against 195 mirrored core records in `cs_tickets` across 8 `complaint_categories` and 6 `cs_agents`. Exactly 36 conversational sessions closed in < 5 minutes via self-service bots are filtered out of mirrored ticketing.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Raw conversational interaction captured in `zd_tickets` (231 rows). |
| Mirrored Ticket | Actionable support ticket synced into `cs_tickets` (195 rows). |
| Self-Service Closure | Inbound conversation resolved and closed under 5 minutes; excluded from `cs_tickets` (36 rows). |
| Escalation Ticket | Tier-2 escalation logged in `cs_escalations` (195 rows). |

## 2. Bespoke Formulas and SLA Targets

- **Mirroring Conversion Rate** = COUNT(`cs_tickets.ticket_id`) ÷ COUNT(`zd_tickets.ticket_id`); target ≥ 80.0%, current = 84.41% (195 ÷ 231).
- **First-Response Time (FRT)** = AVG(`first_responded_at` − `created_at`) from `int_ticket_sla` (24 rows on 2026-08-08); SLA threshold ≤ 15.0 minutes.
- **Refund Claim Rate** = COUNT(`refund_requests.request_id`) ÷ COUNT(`cs_tickets.ticket_id`); current = 65.13% (127 claims, $1,464.00 gross, $11.53 avg).
- **Goodwill Issuance Rate** = COUNT(`goodwill_credits.credit_id`) ÷ COUNT(`cs_tickets.ticket_id`); current = 65.13% (127 credits, $1,345.00 gross, $10.59 avg).

## 3. Status and Entity Encodings

| Stored Value | Meaning | Counts Toward Agent SLA |
| --- | --- | --- |
| `zd_tickets` | Raw inbound customer conversations (231 rows). | No |
| `cs_tickets` | Mirrored agent work items (195 rows). | Yes |
| `cs_escalations` | Escalated customer service tickets (195 rows). | Yes |
| `sub_5m_deflected` | Bot-resolved HelpHub tickets (36 rows filtered). | No |

## 4. Reporting Caveats

- `zd_tickets` (231 rows) contains 36 sub-5-minute deflection records that do not mirror to `cs_tickets`; do not query `zd_tickets` directly for agent performance.
- Staging queue `stg_zd_tickets` (28 rows) exceeds transformed production mart `fct_cs_tickets` (24 rows) by 4 sub-5-minute self-service drops.
- Exactly 127 `refund_requests` ($1,464.00) and 127 `goodwill_credits` ($1,345.00) exist across the 195 `cs_tickets`; each credit is tracked independently.
- Operational SLA tracking tables `int_ticket_sla` and `fct_cs_tickets` currently reflect 24 closed tickets dated 2026-08-08.