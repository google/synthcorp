# Head Office Customer Service Daily Digest — 2026-08-12

Digest as of 2026-08-12 16:00:00 comparing inbound HelpHub conversational volume with mirrored support records across 6 CS agents and 8 complaint categories.

## 1. Terminology

| Term | Definition |
| --- | --- |
| HelpHub Inbound | Omni-channel intake logged in `zd_tickets` (317 total rows). |
| Mirrored Ticket | Support incident ingested into `cs_tickets` (268 total rows). |
| Deflected Closure | Self-service session closed in under 5 minutes without agent touch; omitted from `cs_tickets` (49 rows). |
| Resolution Escalation | Tier-2 escalation tracking entry mirrored in `cs_escalations` (268 total rows). |

## 2. Bespoke Metric Formulas

- **First-Response Minutes**: `TIMESTAMPDIFF(MINUTE, created_at, first_replied_at)` from `int_ticket_sla` (97 rows evaluated for 2026-08-08 to 2026-08-11); compared against thresholds in `zd_sla_policies` (2 policies).
- **Self-Service Deflection Rate**: `(COUNT(zd_tickets.id) - COUNT(cs_tickets.id)) / COUNT(zd_tickets.id)`, resolving to 49 / 317 (15.46%).
- **Refund Claim Total**: SUM(`refund_requests.amount`) across 174 records ($2,016.00 gross; $11.59 average ticket).
- **Goodwill Concession Total**: SUM(`goodwill_credits.amount`) across 174 records ($1,787.50 gross; $10.27 average ticket).

## 3. Status Encodings

| Stored value | Meaning | Counts toward SLA |
| --- | --- | --- |
| `open` | Active ticket in queue awaiting agent handling. | Yes |
| `pending` | Ticket awaiting customer response or 3rd-party investigation. | No |
| `solved` | Agent confirmed solution; subject to CSAT evaluation (223 ratings). | Yes |
| `closed` | Final closure state; excludes sub-5-minute self-service bypasses. | Yes |
| `deflected` | Conversational session self-closed in < 5 minutes; filtered out. | No |

## 4. Reporting Caveats

- Inbound records in `zd_tickets` span 2026-08-01 08:36:54 through 2026-08-12 10:58:58; records past 16:00:00 are unrepresented.
- Exactly 49 sub-5-minute self-service deflection sessions never propagate to `cs_tickets` (268 rows) or `fct_cs_tickets` (97 rows).
- Daily SLA aggregate tables `rpt_cs_sla_daily` contain only 3 completed date partitions (2026-08-08 through 2026-08-10).
- `cs_escalations` matches `cs_tickets` 1:1 at 268 records; tickets lacking an escalation row are sync drops.