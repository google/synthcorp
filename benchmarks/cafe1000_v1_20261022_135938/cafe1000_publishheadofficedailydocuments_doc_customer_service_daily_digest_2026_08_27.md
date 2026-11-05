# Omni-Channel Customer Service Support Digest — 2026-08-27

Operational state at 2026-08-27 16:00:00: 734 raw HelpHub inbound conversations (`zd_tickets`) against 623 mirrored internal records (`cs_tickets`) across 8 complaint categories, handled by 6 agents.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Inbound customer interaction logged directly in `zd_tickets` (734 records). |
| Mirrored Ticket | Qualified support case ingested into internal `cs_tickets` (623 records). |
| Self-Service Deflection | Conversational session resolved in < 5 minutes without agent touch; omitted from `cs_tickets`. |
| Escalation Case | Support case routed to tier-2 handling, captured in `cs_escalations` (623 records). |

## 2. Bespoke Metrics & Formulas

- **Deflection Volume** = COUNT(`zd_tickets.id`) − COUNT(`cs_tickets.id`); exactly 111 sub-5-minute self-service closures filtered from core dispatch.
- **First-Response SLA Target** = Evaluated against 2 active SLA contracts defined in `zd_sla_policies` via `int_ticket_sla` (452 logged tracking rows).
- **Refund Attachment Rate** = COUNT(`refund_requests.id`) ÷ COUNT(`cs_tickets.id`); 405 requests totaling $4,960.50 against 623 tickets (65.01%).
- **Goodwill Credit Value** = SUM(`goodwill_credits.amount`); 405 concessions totaling $4,102.50 issued across mirrored issues.

## 3. Status and Pipeline Encodings

| Stored Value | Source Entity | Operational Volume | Counts in Production SLA |
| --- | --- | --- | --- |
| `zd_tickets` | Raw HelpHub Inbound | 734 rows | No (includes deflections) |
| `cs_tickets` | Core Support System | 623 rows | Yes |
| `stg_zd_tickets` | Intermediate Staging | 532 rows | Yes |
| `fct_cs_tickets` | Reporting Fact Mart | 431 rows | Yes |

## 4. Reporting Caveats

- Sub-5-minute self-service closures account for the 111-record variance between `zd_tickets` (734) and `cs_tickets` (623).
- Warehouse fact `fct_cs_tickets` (431 rows) and SLA tracker `int_ticket_sla` (452 rows) cover 2026-08-08 through 2026-08-26; 2026-08-27 intraday tickets await nightly transformation.
- All 623 qualified tickets in `cs_tickets` have an associated record in `cs_escalations` (100% escalation rate).
- Customer feedback coverage is partial: `zd_satisfaction_ratings` contains 520 responses for 734 raw conversations.