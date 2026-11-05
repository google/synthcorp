# Crisis Communication Plan Reference

## 1. Terminology

| Term | Definition |
| --- | --- |
| Designated Spokesperson | Corporate officer authorized for external press releases; store-level staff are barred from statements. |
| Facility Emergency | Physical infrastructure disruption impacting any of the 20 stores or 1 distribution center. |
| Food Safety Incident | Health event involving ingredient contamination, pathogen exposure, or undeclared allergens. |
| Quality Hold | Immediate inventory quarantine flagged in `quality_holds` preventing sale or transfer. |

## 2. Metrics & Thresholds

- **Emergency Coverage per Store** = SUM(`insurance_policies.amount`) ÷ COUNT(`stores.store_id`). Ground truth totals $22,500,000.00 across 6 policies ($3,750,000.00 average) protecting 20 stores ($1,125,000.00/store).
- **Escalation Response Time** = `cs_tickets.first_response_at` − `cs_tickets.created_at`. Target is < 15 minutes for critical safety tags.
- **District Cluster Threshold** = COUNT(DISTINCT `stores.store_id`) impacted within a single district. If ≥ 2 stores in any of the 6 districts report linked contamination, trigger mandatory Brand recall review.

## 3. Incident Severity Encodings

| Stored value | Meaning | Spokesperson Required |
| --- | --- | --- |
| `LEVEL_1` | Local store facility disruption; no public exposure or media presence. | No |
| `LEVEL_2` | Multi-unit operational failure or isolated customer illness complaint. | Optional |
| `LEVEL_3` | Confirmed foodborne illness, product recall, or regulatory sanction. | Yes |
| `CRITICAL` | Severe casualty, multi-region contamination, or viral press coverage. | Yes |

## 4. Reporting Caveats

- As of 2026-08-01 05:00:00, `incident_reports`, `recall_notices`, `recall_actions`, `quality_holds`, and `temperature_excursions` contain 0 rows.
- All 12 franchisees across 12 territories operate under agreements dated 2026-01-15 requiring immediate escalation to Head Office before public comment.
- Crisis intake routing maps across 8 `complaint_categories` managed by 6 `cs_agents`.
- Store operations span 2 brands and 3 regions; regional press inquiries must route exclusively to Brand Head Office.