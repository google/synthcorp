# Store s02 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Terminal drawer run tracked in `register_sessions` (90 chain rows, 2026-08-01 to 2026-08-05). |
| Z-Report | Final end-of-day POS batch report stored in `pos_s02_z_reports` (12 runs across 2026-08-01 to 2026-08-04). |
| Midday Handover | Shift change between early open (05:30) and afternoon coverage (13:00) per `shift_templates`. |
| Tender Batch | Settled drawer payments captured in `pos_s02_tenders` totaling 477 records. |

## 2. Bespoke Metrics

- **Store s02 Ticket Volume** = COUNT(`pos_s02_tickets`); exactly 496 tickets totaling $4,347.40 gross revenue (mean ticket $8.76).
- **Line Item Revenue** = SUM(`pos_s02_ticket_items.price`); exactly 1,046 items totaling $4,486.75 (mean item price $4.29).
- **Tendered Revenue** = SUM(`pos_s02_tenders.amount`); exactly 477 tender events totaling $4,589.05 (mean tender $9.62).
- **Labor Punch Adherence** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`); exactly 294 punches against 294 assignments and 294 breaks chain-wide.

## 3. Register & Shift Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `pos_s02_tickets` | Store s02 guest transactions (496 rows). | Yes |
| `pos_s02_tenders` | Store s02 tender settlements (477 rows). | Yes |
| `pos_s02_z_reports` | Store s02 daily register closeouts (12 rows). | No |
| `pos_sync_errors` | Chain POS sync errors (2 rows total). | No |

## 4. Reporting Caveats

- `pos_s02_z_reports` spans 2026-08-01 to 2026-08-04; active shift sessions for 2026-08-05 remain open as of simulation time 15:30:00.
- All store operations and shifts run on `America/Los_Angeles` local time.
- Cash drawer balances for ongoing midday sessions have pending drawer counts; chain-wide `register_reconciliations` holds 90 reconciled records.
- POS terminal hardware configs reflect 18 registers across all operational locations.