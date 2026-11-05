# Customer Service Digest & Inbound Reconciliation — 2026-08-10

Operational window 2026-08-01 08:36:54 to 2026-08-10 10:58:29; evaluation timestamp 2026-08-10 16:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Raw conversational volume logged in `zd_tickets` (253 rows). |
| Mirrored Ticket | Ingested core service ticket logged in `cs_tickets` (214 rows). |
| Self-Service Deflection | Ticket filtered out due to sub-5-minute closure; exactly 39 tickets omitted from mirroring. |
| Escalation Ticket | Ticket escalated to level-2 support; 214 records tracked in `cs_escalations`. |

## 2. Bespoke Metrics & Formulas

- **First-Response SLA Target**: Governed by policies in `zd_sla_policies` (2 rows); performance evaluated via `int_ticket_sla` (44 rows) and aggregated in `rpt_cs_sla_daily` (2 rows).
- **First-Response Minute Average**: `AVG(first_response_time_minutes)` derived from response timestamps in `int_ticket_sla`.
- **Deflection Ratio**: `(COUNT(zd_tickets) - COUNT(cs_tickets)) / COUNT(zd_tickets)` = (253 − 214) ÷ 253 = 15.42%.
- **Goodwill Recovery Cost**: `SUM(amount)` from `goodwill_credits` ($1,437.50 across 139 rows) evaluated alongside `refund_requests` ($1,586.50 across 139 rows).

## 3. Status and Entity Encodings

| Stored Value / Table | Meaning | Row Count | Digest Inclusion |
| --- | --- | --- | --- |
| `complaint_categories` | Configured taxonomy classifications | 8 rows | Yes |
| `cs_agents` | Provisioned customer service agents | 6 rows | Yes |
| `stg_zd_tickets` | Staging inbound ticket delta | 52 rows | Yes |
| `fct_cs_tickets` | Warehouse ticket fact entries (20260808–20260809) | 44 rows | Yes |

## 4. Reporting Caveats

- Inbound HelpHub tickets total 253, but warehouse analytical modeling (`fct_cs_tickets`) only covers 44 rows for dates 20260808 through 20260809.
- Sub-5-minute self-service closures account for exactly 39 tickets present in `zd_tickets` but absent from `cs_tickets`.
- `cs_ticket_messages` and `cs_satisfaction_ratings` contain 0 rows in production, whereas raw ratings reside in `zd_satisfaction_ratings` (178 rows) and `stg_zd_satisfaction_ratings` (37 rows).
- `refund_requests` and `goodwill_credits` share a strictly balanced volume of 139 records each.