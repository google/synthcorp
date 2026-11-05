# Store s02 Shift Handover Reference Note

Store s02 operational baseline through 2026-08-20 15:30:00: 2,403 tickets ($25,673.63 gross, $10.68 average ticket), 5,862 ticket items ($26,505.85 gross, $4.52 average ticket), 2,316 tenders ($27,226.77 gross), and 57 Z-reports.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Active POS trading cycle in `register_sessions` spanning drawer open to Z-report closure. |
| Midday Handover | Staffing and till custody transfer between opening (05:30) and afternoon (13:00) templates. |
| Drawer Balancing | Physical audit reconciling counted cash drawer against expected session tenders. |

## 2. Metric Formulas and Thresholds

- **Average Ticket Value** = SUM(`amount`) ÷ COUNT(`ticket_id`) from `pos_s02_tickets`; target baseline is $10.68.
- **Item Unit Yield** = SUM(`amount`) ÷ COUNT(`item_id`) from `pos_s02_ticket_items`; target baseline is $4.52.
- **Tender Variance** = SUM(`amount` in `pos_s02_tenders`) − SUM(`amount` in `pos_s02_tickets`); tracks differential from tip/tax ($27,226.77 vs $25,673.63).
- **Shift Punch Ratio** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`); operational target is exactly 1.00 (system-wide 1,233 punches to 1,233 assignments).

## 3. Status Encodings

| Stored value | Meaning | Counts toward sales |
| --- | --- | --- |
| `ZREL` | Zero-balance promotional release or standard loyalty redemption. | No |
| `OPEN` | Active register session currently accepting customer tenders. | Yes |
| `RECONCILED` | Concluded register session locked and posted to Z-report. | Yes |

## 4. Reporting Caveats

- Z-reports in `pos_s02_z_reports` span 2026-08-01 to 2026-08-19; 2026-08-20 midday register sessions remain active until evening reconciliation.
- Shift assignments in `shift_templates` govern store s02 between 05:30 and 13:00 America/Los_Angeles.
- Tenders in `pos_s02_tenders` include tip allocations ($11.76 average tender vs $10.68 base ticket).