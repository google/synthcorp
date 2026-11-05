# Store s05 Shift Handover Note

Operational status for Store s05 as of 2026-08-21 15:30:00 (America/Los_Angeles). POS tickets log 1,707 transactions ($18,672.07 gross, average ticket $10.94), 4,238 ticket items ($19,182.50), and 1,649 tenders ($19,785.68).

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational period linking `register_sessions`, `cash_drawer_counts`, and `register_reconciliations`. |
| Z-Report | Final end-of-day register closure; Store s05 generated 40 Z-reports across 2026-08-01 to 2026-08-20. |
| Midday Handover | Operational transition window covering shift templates starting between 05:30 and 13:00. |
| Tender Discrepancy | Variance between `pos_s05_tenders` ($19,785.68) and closed `pos_s05_tickets` ($18,672.07). |

## 2. Bespoke Metrics & Formulas

- **Average Ticket Size** = SUM(`total_amount`) ÷ COUNT(`ticket_id`) from `pos_s05_tickets`; historical baseline is $10.94.
- **Item Price Average** = SUM(`extended_amount`) ÷ COUNT(`item_id`) from `pos_s05_ticket_items`; benchmark is $4.53.
- **Tender Variance** = SUM(`tender_amount`) from `pos_s05_tenders` − SUM(`total_amount`) from `pos_s05_tickets`; threshold flag if absolute diff > $0.00.
- **Coverage Completion Rate** = COUNT(`time_punches`) ÷ COUNT(`shift_assignments`); target is 1.00 (system-wide 1,295 punches to 1,295 assignments).

## 3. Status Encodings

| Stored value | Meaning | Counts toward labor / sales |
| --- | --- | --- |
| `OPEN` | Active register session or shift currently in progress at handover. | Yes (in-flight) |
| `CLOSED` | Balanced register session verified against `cash_drawer_counts`. | Yes |
| `RECONCILED` | Session audited and posted to `pos_s05_z_reports`. | Yes |
| `ZREL` | Zero-balance release or loyalty member administrative action code. | No |

## 4. Reporting Caveats

- Z-reports in `pos_s05_z_reports` cover through 2026-08-20; 2026-08-21 midday sessions remain open until scheduled close.
- Cumulative tender gross ($19,785.68) includes unbatched tips and split tenders exceeding ticket merchandise subtotal ($18,672.07).
- Shift template windows range from 05:30 to 13:00; midday crossover staffing requires auditing time punches across both morning and afternoon schedules.
- Inventory waste, sanitation checks, and register drawer counts reset on Z-report cut, not calendar midnight.