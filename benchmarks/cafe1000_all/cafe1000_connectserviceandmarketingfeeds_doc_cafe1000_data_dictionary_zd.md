# HelpHub Support Desk Data Dictionary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Requester | End-user submitting the support inquiry (`zd_tickets.requester_id` -> `zd_users.id`). |
| Assignee | Support staff member allocated to the ticket (`zd_tickets.assignee_id` -> `zd_users.id`). |
| Routing Group | Operational queue assignment (`zd_tickets.group_id` -> `zd_groups.id`). |
| CSAT Score | Customer satisfaction indicator recorded in `zd_satisfaction_ratings.score`. |

## 2. Metric Formulas and Routing Rules

- **First Response Time (FRT)** = Earliest `zd_ticket_comments.created_at` (where `is_public = true` and `author_id = assignee_id`) minus `zd_tickets.created_at`.
- **Full Resolution Time** = `zd_tickets.solved_at` minus `zd_tickets.created_at`, measured against policy thresholds in `zd_sla_policies`.
- **CSAT %** = COUNT(`zd_satisfaction_ratings.id` WHERE `score = 'good'`) ÷ COUNT(`zd_satisfaction_ratings.id` WHERE `score IN ('good', 'bad')`).
- **Ticket Routing Rule** = Triaged upon creation into one of 4 defined groups in `zd_groups` based on custom metadata stored in `zd_ticket_field_values` across 6 registered `zd_ticket_fields`.

## 3. Status Lifecycle Encodings

| Stored Value | Meaning | Counts as Open Backlog |
| --- | --- | --- |
| `new` | Received but not assigned or modified by an agent | Yes |
| `open` | Assigned to an agent; actively being worked | Yes |
| `pending` | Waiting for additional requester response | Yes |
| `solved` | Agent supplied resolution; pending customer confirmation | No |
| `closed` | Final state; immutable and locked against updates | No |

## 4. Reporting Caveats

- As of simulation timestamp 2026-08-01 07:00:00, execution tables (`zd_tickets`, `zd_ticket_comments`, `zd_ticket_field_values`, `zd_satisfaction_ratings`, `zd_ticket_audits`) contain 0 rows.
- Baseline configuration tables contain 200 `zd_users`, 30 `zd_organizations`, 12 `zd_tags`, 10 `zd_macros`, 6 `zd_ticket_fields`, 4 `zd_groups`, and 2 `zd_sla_policies`.
- CSAT calculations must exclude unrated tickets; only stored strings `'good'` and `'bad'` enter satisfaction metrics.
- Closed tickets cannot change state; re-opened inquiries generate a new ticket referenced in audit history.