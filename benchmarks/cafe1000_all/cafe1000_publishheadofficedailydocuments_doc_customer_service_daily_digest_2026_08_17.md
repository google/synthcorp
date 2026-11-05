# Customer Service Daily Digest — 2026-08-17

Operational digest as of 2026-08-17 16:00:00 covering 452 HelpHub raw tickets (`zd_tickets`) against 383 mirrored core customer support tickets (`cs_tickets`) handled by 6 agents across 8 complaint categories.

## Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Raw omni-channel ticket intake in `zd_tickets` (452 rows, window 2026-08-01 08:36:54 to 2026-08-17 10:57:11). |
| Mirrored Ticket | Production ticket ingested into `cs_tickets` (383 rows) having paired escalation records in `cs_escalations` (383 rows). |
| Self-Service Closure | Inbound HelpHub session resolved within 5 minutes without agent touch; filtered before promotion to `cs_tickets`. |
| Escalation Record | Row in `cs_escalations` tracking remediation workflows, refund requests, or goodwill adjustments. |

## Bespoke Metrics & Thresholds

- **First-Response SLA Target**: Threshold is 15 minutes; calculated as `first_reply_time_minutes` from `int_ticket_sla` (204 rows) evaluated against policy target in `zd_sla_policies` (2 rows).
- **Self-Service Filter Rate**: `(COUNT(zd_tickets.id) - COUNT(cs_tickets.id)) / COUNT(zd_tickets.id)`; filters out sub-5-minute conversational resolutions (69 tickets filtered).
- **Remediation Attachment Rate**: Ratio of tickets issuing financial remediation; calculated as `COUNT(refund_requests.id)` (248 records, $2,945.50 total) ÷ `COUNT(cs_tickets.id)` (383 rows).
- **Goodwill Credit Ratio**: Total issued goodwill credits (`goodwill_credits`, 248 records, $2,485.00 total) ÷ total refund requests gross amount ($2,945.50).

## Status Encodings

| Stored value | Meaning | Counts toward SLA |
| --- | --- | --- |
| `closed` | Ticket resolved and finalized; verified resolution in `cs_tickets`. | Yes |
| `solved` | Agent marked solved; pending customer confirmation. | Yes |
| `pending` | Ticket awaiting customer response or supplier investigation. | No |
| `open` | Unresolved active ticket assigned to one of 6 `cs_agents`. | Yes |
| `new` | Inbound intake awaiting initial triage or routing. | Yes |

## Reporting Caveats

- Warehouse fact table `fct_cs_tickets` contains 183 rows spanning only 2026-08-08 through 2026-08-16; it does not yet reflect 2026-08-17 intraday receipts.
- Sub-5-minute self-service closures exist strictly in `zd_tickets` and are excluded from `cs_tickets` and downstream `agg_cs_day` (8 rows).
- Financial remediation entries in `refund_requests` ($2,945.50) and `goodwill_credits` ($2,485.00) link 1:1 across 248 records each.
- SLA performance summaries in `rpt_cs_sla_daily` cover 8 reporting rows across the 2026-08-08 to 2026-08-16 staging window.