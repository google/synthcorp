# Customer Complaint Resolution Report — Reference Note

Operational snapshot as of 2026-08-08 11:00:00 across 20 store locations.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Support Ticket | A logged customer issue in `cs_tickets` (175 rows) handled across 6 agents (`cs_agents`). |
| External Ticket | Raw Zendesk ticket in `zd_tickets` (207 rows, earliest 2026-08-01 08:36:54, latest 2026-08-08 10:52:52). |
| POS Refund | Store-register reversal logged in `refunds` (16 records, $72.00 gross, average $4.50). |
| CS Recovery | Centralized compensation issued via `refund_requests` paired with `goodwill_credits`. |

## 2. Metric Formulas and Thresholds

- **CS Refund Amount** = SUM(`amount`) from `refund_requests`; 114 records totaling $1,309.00 (mean $11.48).
- **Goodwill Recovery Value** = SUM(`credit_amount`) from `goodwill_credits`; 114 records totaling $1,207.50 (mean $10.59).
- **Store-Level Refund Rate** = SUM(`amount`) from `refunds` across store registers ($72.00 total; benchmark threshold $6.00 per standard single-item beverage resolution).
- **Escalation Coverage** = COUNT(`escalation_id`) from `cs_escalations` ÷ COUNT(`ticket_id`) from `cs_tickets`; 175 escalations / 175 tickets (100.0%).

## 3. Classification and Category Encodings

| Stored entity / code | Meaning | Escalation tracking |
| --- | --- | --- |
| `complaint_categories` | 8 distinct root-cause categories mapped to `cs_tickets`. | Yes |
| `cs_escalations` | Tier-2 routing for service recovery; 175 entries recorded. | Yes |
| `refund_requests` | Formal refund claims; 114 records filed for $1,309.00. | Yes |
| `goodwill_credits` | Supplementary store-credit recovery; 114 records for $1,207.50. | Yes |
| `incident_reports` | Store-level physical safety or facility incidents; 17 records. | No |

## 4. Reporting Caveats

- In-store register refunds (`refunds`: 16 rows, $72.00) do not link directly to `cs_tickets`; query `refund_requests` for customer service interventions.
- Detail tables `cs_ticket_messages`, `cs_ticket_tags`, and `cs_macros` contain 0 rows; ticket text audits must query `zd_ticket_comments` (207 rows).
- CS satisfaction surveys in `cs_satisfaction_ratings` have 0 rows; customer sentiment analysis must read `zd_satisfaction_ratings` (146 rows).
- Central goodwill recovery strictly matches refund claims 1:1 (both `refund_requests` and `goodwill_credits` record exactly 114 rows).