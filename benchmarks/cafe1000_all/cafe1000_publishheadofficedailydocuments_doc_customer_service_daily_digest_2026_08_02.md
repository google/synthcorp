# Customer Service Daily Digest — Operational Reference

Digest timestamp: 2026-08-02 16:00:00. Inbound window: 2026-08-01 08:36:54 to 2026-08-02 10:51:53.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Conversational session captured externally in `zd_tickets` (51 records). |
| Mirrored Ticket | Production ticket ingested into core `cs_tickets` (43 records across 6 `cs_agents`). |
| Deflected Closure | HelpHub conversation solved via self-service in < 5 minutes; excluded from `cs_tickets`. |
| Escalation Tier | Internal transfer row logged in `cs_escalations` (43 records). |

## 2. Metrics

- **Self-Service Deflection Rate** = (`zd_tickets` count − `cs_tickets` count) ÷ `zd_tickets` count. Ground truth: (51 − 43) ÷ 51 = 15.69% (8 deflected sessions).
- **First-Response SLA Target** = Evaluated against 2 active configurations in `zd_sla_policies` via `first_reply_time_minutes` from `zd_tickets`.
- **Refund Request Rate** = SUM(`amount`) ÷ COUNT(`refund_requests`). Ground truth: $373.50 across 28 rows (average $13.34).
- **Goodwill Credit Rate** = SUM(`amount`) ÷ COUNT(`goodwill_credits`). Ground truth: $332.50 across 28 rows (average $11.88).

## 3. Status and Distribution Encodings

| Stored value | Meaning | Counts toward `cs_tickets` |
| --- | --- | --- |
| `zd_tickets` | Omni-channel HelpHub intake (51 rows across 4 `zd_groups`, 30 `zd_organizations`). | No (raw source) |
| `cs_tickets` | Operational customer service tickets; partitioned into 8 `complaint_categories`. | Yes (43 rows) |
| `cs_escalations` | Routed to escalated agent workflows; exactly 1:1 with core tickets. | Yes (43 rows) |
| `refund_requests` | Associated monetary reversal claim filed during support resolution. | Yes (28 rows) |
| `goodwill_credits` | Customer appeasement concession issued during support resolution. | Yes (28 rows) |

## 4. Reporting Caveats

- HelpHub sessions with resolution duration under 5 minutes are filtered prior to mirroring (51 `zd_tickets` down to 43 `cs_tickets`).
- Satisfaction ratings reside exclusively in `zd_satisfaction_ratings` (36 rows); core `cs_satisfaction_ratings` contains 0 rows.
- Ticket audit history and communication logs (`cs_ticket_messages`, `cs_ticket_tags`, `zd_ticket_audits`) contain 0 rows; evaluate lifecycle metrics from parent ticket timestamps.
- All 43 operational tickets correspond 1:1 with `cs_escalations` records across 6 active agents.