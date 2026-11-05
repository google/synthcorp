# Store s04 Staff Meeting Minutes - Week Ending 2026-08-21 18:00:00

Operational review for store s04 covering barista shift allocations, sanitation protocol adherence, and guest experience through 2026-08-21 17:00:00.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Shift Assignment | A planned barista work block in `shift_assignments` (1,295 system rows, templates starting 05:30 to 13:00). |
| Sanitation Check | Routine cleanliness validation recorded in `sanitation_checks` (336 chain rows, 2026-08-01 to 2026-08-21). |
| Comp Ratio | Store complimentary drink and void value relative to gross sales, tracked in `rpt_shift_comp_ratio_daily`. |
| Goodwill Credit | Post-service satisfaction resolution logged in `goodwill_credits` (316 rows, totaling $3,197.50). |

## 2. Bespoke Metric Formulas & Targets

- **Store s04 Average Ticket** = SUM(`pos_s04_tickets.amount`) ÷ COUNT(`pos_s04_tickets.ticket_id`). Realized average is $10.93 across 1,676 tickets ($18,321.95 total).
- **Modifier Attach Cost** = SUM(`receipt_line_modifiers.amount`) ÷ COUNT(`receipt_line_modifiers.modifier_id`). Benchmark is $0.73 across 27,984 network records ($20,313.45).
- **Goodwill Recovery Value** = SUM(`goodwill_credits.amount`) ÷ COUNT(`goodwill_credits.id`). Averaged $10.12 per incident across 316 guest issues.
- **Grinder Calibration Variance** = Measured burr dial setting range from `grinder_calibrations`. Must remain between 15.0 and 38.0.

## 3. Status Encodings & Operational States

| Stored value | Meaning | Counts |
| --- | --- | --- |
| `pos_s04_tickets` | Counter POS orders completed at s04 (1,676 tickets, $18,321.95 gross). | Yes |
| `pos_s04_tenders` | Processed payments collected at s04 (1,605 tenders, $19,381.90 gross). | Yes |
| `pos_s04_z_reports` | End-of-day register balancing batches (40 records through 2026-08-20). | Yes |
| `health_inspections` | Formal health inspections (1 network inspection on 2026-08-10 10:00:00). | Yes |

## 4. Reporting Caveats

- Store s04 POS tender exports (`pos_s04_tenders` = $19,381.90) exceed ticket face amounts ($18,321.95) due to multi-tender transactions and tips.
- Register z-reports for store s04 cover only through 2026-08-20; 2026-08-21 register reconciliation is pending close of business.
- Health inspection findings (`inspection_findings` = 3 rows) postdated the health inspection by 24 hours on 2026-08-11.
- Tip pool records (`tip_pools` = 168 rows chain-wide, $28,173.11) require manual shift matching; `tip_allocations` currently has 0 rows.