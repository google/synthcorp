# Store s04 Staff Meeting Minutes - Week Ending 2026-08-28 18:00:00

## Terminology

| Term | Definition |
| --- | --- |
| Shift Allocation | Assigned barista scheduling block in `shift_assignments` matched to `sched_shifts`. |
| Sanitation Check | Food safety and cleanliness log logged in `sanitation_checks` across opening, mid, and close. |
| Guest Survey Response | Feedback record captured in `customer_surveys` and itemized in `survey_responses`. |
| Z-Report Reconciliation | Daily register closeout verified via `pos_s04_z_reports` against `pos_s04_tenders`. |

## Metrics and Thresholds

- **Barista Shift Compliance Rate** = COUNT(`time_punches.punch_id`) ÷ COUNT(`shift_assignments.assignment_id`); threshold is ≥ 0.98.
- **Sanitation Log Adherence** = COUNT(`sanitation_checks.check_id`) against daily requirement; store s04 contributed to the network's 448 logged checks.
- **Average Guest Ticket** = SUM(`pos_s04_tickets.total_amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`); store s04 realized $11.64 across 2,242 tickets ($26,094.90 total).
- **Modifier Attach Performance** = COUNT(`pos_s04_ticket_items.item_id`) ÷ COUNT(`pos_s04_tickets.ticket_id`); store s04 logged 5,910 ticket items ($26,881.85 gross).

## Encodings and Statuses

| Stored Value | Meaning | Counts Toward Operations |
| --- | --- | --- |
| `COMPLETED` | Fully worked shift punch in `time_punches` (network total 1,682 punches). | Yes |
| `RESOLVED` | Completed customer inquiry in `cs_tickets` without escalation. | Yes |
| `ESCALATED` | Service failure escalated in `cs_escalations` (network total 643 records). | No |
| `CLOSED` | Balanced end-of-day register batch in `pos_s04_z_reports` (54 runs). | Yes |

## Reporting Caveats

- Store s04 POS ticket count (2,242 tickets) excludes pre-order voids logged prior to register batch generation.
- The 54 `pos_s04_z_reports` cover operations through 2026-08-27; the 2026-08-28 evening register session close remains open until end of service.
- Third-party delivery tickets for store s04 settle via external reconciliation pipelines and are excluded from POS register tenders ($27,595.14 across 2,147 tender rows).
- Guest sentiment metrics pull from 32 system-wide `customer_surveys` and 192 `survey_responses` logged between 2026-08-07 and 2026-08-28.