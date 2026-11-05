# HelpHub Ticketing SLA Policy & Ingestion Reference

## Terminology

| Term | Definition |
| --- | --- |
| HelpHub Sync Pipeline | Ingestion pipeline loading tickets into `cs_tickets`. |
| 5-Minute Spam Rule | Ingestion rule discarding tickets resolved/closed within 5 minutes of creation as noise. |
| First Response Time (FRT) | Elapsed minutes from `created_at` to `first_response_at`. |
| Full Resolution Time (TTR) | Elapsed minutes from `created_at` to `closed_at`. |

## Metric Formulas and SLA Thresholds

- **Spam / Noise Discard Filter**: Exclude ticket if `TIMESTAMPDIFF(MINUTE, created_at, closed_at) <= 5`. Discarded rows do not enter `cs_tickets`.
- **First Response SLA Met**: `TIMESTAMPDIFF(MINUTE, created_at, first_response_at) <= sla_target_minutes`. Benchmark target is 15 minutes for urgent, 60 minutes for standard.
- **Resolution SLA Met**: `TIMESTAMPDIFF(HOUR, created_at, closed_at) <= resolution_target_hours`. Target is 4 hours for urgent, 24 hours for standard.
- **Agent Workload**: `COUNT(ticket_id)` allocated across active records in `cs_agents` (current active count: 6).

## Status Encodings

| Stored value | Meaning | Included in SLA metrics |
| --- | --- | --- |
| `NEW` | Unassigned ticket awaiting triage. | Yes |
| `OPEN` | Assigned to agent; awaiting internal action. | Yes |
| `PENDING` | Awaiting customer response; clock continues. | Yes |
| `RESOLVED` | Solution provided; awaiting closure confirmation. | Yes |
| `CLOSED` | Final resolution confirmed (> 5 minutes total lifetime). | Yes |
| `DISCARDED` | Dropped by 5-minute spam filter; never staged to `cs_tickets`. | No |

## Reporting Caveats

- Tickets closed within 5 minutes of creation are dropped upstream by the synchronization pipeline; queries against `cs_tickets` will not find spam rows.
- Current database snapshot at 2026-08-01 05:00:00 contains 0 rows in `cs_tickets`, 6 rows in `cs_agents`, and 8 rows in `complaint_categories`.
- Response benchmarks apply only during operational service hours; out-of-hours timestamps accrue toward raw duration unless adjusted by business calendar shifts.