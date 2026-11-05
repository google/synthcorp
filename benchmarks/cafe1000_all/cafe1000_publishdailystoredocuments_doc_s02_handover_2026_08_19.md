# Store s02 Shift Handover Reference Note

## 1. Terminology

| Term | Definition |
| --- | --- |
| Register Session | Operational span in `register_sessions` tied to a physical POS terminal in `registers` (18 network units). |
| Z-Report | Register terminal closing report in `pos_s02_z_reports` reconciling daily register totals. |
| Midday Handover | Transition between morning (opens 05:30) and afternoon (starts 13:00) per `shift_templates`. |
| Cash Variance | Net difference between actual cash in `cash_drawer_counts` and target in `register_reconciliations`. |

## 2. Bespoke Metrics & Thresholds

- **Cash Discrepancy** = `cash_drawer_counts.counted_amount` − `register_reconciliations.expected_amount`. Variance threshold is $0.00; network total variance is -$23.00 across 198 rows in `int_cash_variances`.
- **Ticket Attach Rate** = COUNT(`pos_s02_ticket_items.ticket_item_id`) ÷ COUNT(`pos_s02_tickets.ticket_id`). Store s02 baseline is 2.43 items/ticket (5,534 items across 2,273 tickets).
- **Grinder Calibration Tolerance** = `grinder_calibrations.setting_value`. Operational dial-in window is strictly 15.0 to 38.0 across 306 calibrations.
- **Break Compliance Rate** = COUNT(`break_records.break_id`) ÷ COUNT(`time_punches.punch_id`). Handover requires a 1.0 parity ratio (1,164 breaks across 1,164 punches).

## 3. Status Encodings

| Stored value | Meaning | Counts toward handover |
| --- | --- | --- |
| `RECONCILED` | Session finalized; drawer verified across 342 `register_reconciliations` rows. | Yes |
| `OPEN` | Active midday session in `register_sessions`; drawer currently uncounted. | No |
| `SYNC_ERROR` | Terminal transmission failure; logged in `pos_sync_errors` (8 records). | No |

## 4. Reporting Caveats

- Handover at 2026-08-19 15:30:00 captures open midday sessions; historical Z-reports (`pos_s02_z_reports`, 54 rows) cover through 2026-08-18.
- Store s02 ticket revenue is $24,196.88 across 2,273 tickets, while `pos_s02_tenders` totals $25,667.37 across 2,189 transactions; do not join without tender deduplication.
- Coverage relies on 1,164 `shift_assignments` matching 1,164 `time_punches`; unpunched shifts invalidate register operator accountability.
- Register sessions across all stores total 342 in `register_sessions` matching 342 `cash_drawer_counts`; s02 session data must filter strictly by s02 terminal configs.