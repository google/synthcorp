# Store s02 Opening and Closing Checklist

## 1. Terminology

| Term | Definition |
| --- | --- |
| Opening checklist | Morning preparation tasks scheduled starting at shift template 05:30. |
| Grinder calibration | Particle size verification recorded in `grinder_calibrations` between 18.0 and 35.0. |
| Z-Report | Final end-of-day register settlement generated in `pos_s02_z_reports`. |
| Register reconciliation | Verification of counted funds against session totals in `register_reconciliations`. |
| Sanitation routine | Hygiene inspection cycle recorded in `sanitation_checks` across operating shifts. |

## 2. Settlement and Verification Metrics

- **Total tender settlement** = SUM(`pos_s02_tenders.amount`); evaluates to $1,118.60 across 120 tender transactions.
- **Gross ticket sales** = SUM(`pos_s02_tickets.amount`); evaluates to $1,046.33 across 124 records with an average ticket of $8.44.
- **Item volume count** = COUNT(`pos_s02_ticket_items.item_id`); evaluates to 252 items totaling $1,078.75 (average $4.28 per item).
- **Grinder calibration band** = `grinder_calibrations.setting`; acceptable calibration readings range from 18.0 to 35.0.

## 3. Reporting Caveats

- Store s02 timestamps observe `America/Los_Angeles`; operational date groupings must not be evaluated in UTC.
- All 3 `pos_s02_z_reports` cover 2026-08-01; 2026-08-02 closing reconciliations remain unfinalized as of the 2026-08-02 15:30:00 timestamp.
- Recorded tenders ($1,118.60 over 120 records) exceed ticket totals ($1,046.33 over 124 records) due to card settlement processing and tip line additions.
- Network-level routine verification relies on 32 `sanitation_checks`, 128 `temperature_readings`, and 36 `cash_drawer_counts` across 18 registers.