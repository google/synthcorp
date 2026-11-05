# Head Office Customer Service Daily Digest — 2026-08-01 16:00:00

Digest covering HelpHub conversational intake against mirrored support tickets, resolution rates, and SLA benchmarks for 2026-08-01.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Raw conversational intake recorded in `zd_tickets` (25 rows between 08:36:54 and 11:58:52). |
| Mirrored Ticket | Production record in `cs_tickets` (21 rows) synchronized from HelpHub after deflection filtering. |
| Self-Service Deflection | Inbound ticket resolved and closed in under 5 minutes without agent assignment (4 rows dropped). |
| Goodwill Credit | Discretionary customer allowance stored in `goodwill_credits` (14 rows, $167.50 gross). |

## 2. Bespoke Metrics & Thresholds

- **Deflection Ratio** = (COUNT(`zd_tickets.id`) − COUNT(`cs_tickets.id`)) ÷ COUNT(`zd_tickets.id`). Baseline filter drops tickets where `zd_tickets.created_at` to closure is < 5 minutes (4 dropped, 16.0% deflection).
- **First-Response Average** = AVG(`first_response_minutes`) calculated against SLA criteria defined in `zd_sla_policies` (2 policies active across 6 agents in `cs_agents`).
- **Escalation Coverage** = COUNT(`cs_escalations.id`) ÷ COUNT(`cs_tickets.id`). Exactly 21 of 21 mirrored tickets register an associated row in `cs_escalations` (100% escalation rate).
- **Concession Value Average** = SUM(`goodwill_credits.amount`) ÷ COUNT(`goodwill_credits.id`). Averages $11.96 per credit ($167.50 total across 14 records), complementing 14 rows in `refund_requests` ($202.00 total, $14.43 average).

## 3. Status Code and Category Encodings

| Stored value | Meaning | Included in mirrored metrics |
| --- | --- | --- |
| `< 5m_closed` | HelpHub self-service auto-resolution; 4 tickets filtered. | No |
| `cs_tickets` | Standard mirrored queue entry; 21 tickets across 8 `complaint_categories`. | Yes |
| `cs_escalations` | Multi-tier agent handling; 21 tickets assigned to 6 `cs_agents`. | Yes |
| `refund_requests` | Formal cash refund claims; 14 tickets approved ($202.00). | Yes |

## 4. Reporting Caveats

- HelpHub records 25 `zd_tickets`, but downstream customer service performance analyses must join on `cs_tickets` (21 rows) to exclude sub-5-minute deflections.
- All 21 mirrored `cs_tickets` triggered entries in `cs_escalations`; unescalated ticket metrics cannot be evaluated for this operating window.
- Exactly 14 of 21 mirrored tickets received concurrent goodwill credits and refund request processing.
- All agent-handled ticket records occurred within the operational window 2026-08-01 08:36:54 through 11:58:52.