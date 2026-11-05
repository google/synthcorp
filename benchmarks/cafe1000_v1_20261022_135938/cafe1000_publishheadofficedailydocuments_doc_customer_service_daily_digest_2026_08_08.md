# Head Office Customer Service Daily Digest — 2026-08-08 16:00:00

Digest across HelpHub conversational intake and mirrored backend support tickets covering operational window 2026-08-01 08:36:54 to 2026-08-08 10:52:52.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Raw conversational intake session captured in `zd_tickets` (207 total records). |
| Mirrored Ticket | Qualified operational support inquiry ingested into `cs_tickets` (175 total records). |
| Deflected Inbound | Low-touch conversational session resolved via self-service and closed in < 5 minutes (32 tickets). |
| Escalation Row | Ingested case routed to tier-2 or specialist support tracked in `cs_escalations` (175 records). |

## 2. Metrics

- **Deflection Rate** = (`COUNT(zd_tickets)` [207] − `COUNT(cs_tickets)` [175]) ÷ `COUNT(zd_tickets)` [207]; filters 32 sub-5-minute self-service closures (15.46%).
- **First-Response SLA Attainment** = Average elapsed minutes between `zd_tickets.created_at` and initial comment against thresholds in `zd_sla_policies` (2 active policies).
- **Goodwill to Refund Ratio** = `SUM(goodwill_credits.amount)` ($1,207.50 across 114 rows) ÷ `SUM(refund_requests.amount)` ($1,309.00 across 114 rows).
- **Survey Response Rate** = `COUNT(zd_satisfaction_ratings)` (146 ratings) ÷ `COUNT(cs_tickets)` (175 tickets).

## 3. Status and Resolution Encodings

| Stored Value | Meaning | Counts Toward Agent Workload |
| --- | --- | --- |
| `DEFLECTED` | HelpHub session terminated within 5 minutes without agent dispatch (32 rows). | No |
| `MIRRORED` | Conversational ticket ported into `cs_tickets` across 8 `complaint_categories` (175 rows). | Yes |
| `ESCALATED` | Mirrored ticket forwarded to escalation queue (`cs_escalations`, 175 rows). | Yes |
| `REFUND_PENDING` | Case tied to formal reimbursement review (`refund_requests`, 114 rows). | Yes |

## 4. Reporting Caveats

- HelpHub intake (`zd_tickets`, 207 rows) exceeds backend queue (`cs_tickets`, 175 rows) by exactly 32 sub-5-minute deflected sessions; queries evaluating agent SLA must omit these 32 records.
- All 175 ingested `cs_tickets` currently possess an active parallel entry in `cs_escalations` (175 rows) allocated across 6 `cs_agents`.
- In-table message tracking relies entirely on `zd_ticket_comments` (207 rows); internal tables `cs_ticket_messages`, `cs_ticket_tags`, and `cs_macros` contain 0 rows.
- Customer satisfaction scores reside in `zd_satisfaction_ratings` (146 rows); the native `cs_satisfaction_ratings` table contains 0 rows.