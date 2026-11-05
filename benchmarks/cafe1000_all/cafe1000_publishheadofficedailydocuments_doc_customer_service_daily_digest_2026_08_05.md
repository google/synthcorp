# Customer Service Performance Digest — 2026-08-05

Digest through 2026-08-05 16:00:00 tracking HelpHub conversations against mirrored customer service tables.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Volume | Total inbound conversations logged in `zd_tickets` (133 raw records). |
| Mirrored Ticket | Core service record ingested into `cs_tickets` (112 rows). |
| Self-Service Deflection | Inbound ticket closed in < 5 minutes without human routing (21 filtered tickets). |
| Escalation Record | Secondary investigation logged in `cs_escalations` (112 rows, 1:1 parity with tickets). |

## 2. Metric Formulas and Thresholds

- **Deflection Count** = COUNT(`zd_tickets.id`) − COUNT(`cs_tickets.id`); exactly 21 tickets deflected via sub-5-minute self-service closures.
- **Refund Rate** = COUNT(`refund_requests.id`) ÷ COUNT(`cs_tickets.id`); 73 requests logged totaling $879.00 (mean $12.04).
- **Goodwill Issuance** = SUM(`goodwill_credits.amount`); 73 credits granted totaling $780.00 (mean $10.68).
- **SLA Breach Threshold** = Evaluated against 2 configured `zd_sla_policies` across 6 active `cs_agents`.

## 3. Status and Entity Encodings

| Stored Value | Meaning | Mirrored in cs_tickets |
| --- | --- | --- |
| `< 5 min resolution` | Deflected automated self-service closure (21 raw HelpHub tickets). | No |
| `complaint_categories` | 8 registered categories classification taxonomy. | Yes |
| `cs_escalations` | Triage escalation rows linked to internal agents (112 records). | Yes |
| `zd_satisfaction_ratings`| Completed customer satisfaction survey responses (94 rows). | Yes |

## 4. Reporting Caveats

- HelpHub conversation window spans 2026-08-01 08:36:54 through 2026-08-05 10:49:57.
- Exactly 21 of 133 `zd_tickets` are suppressed from `cs_tickets` due to sub-5-minute automated closures.
- Every active `cs_tickets` row (112 total) has an accompanying record in `cs_escalations`.
- CSAT is incomplete: only 94 ratings exist for 112 mirrored tickets; `cs_ticket_messages` contains 0 rows.