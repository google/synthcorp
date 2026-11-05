# Cascadia Mutual Insurance Company — Agency & Agent Commission Schedule

As of `2026-08-01 00:00:00`, all core and compensation tables (`agencies`, `agents`, `policies`, `invoices`, `premium_payments`, `customer_remittances`, `commission_statements`) hold 0 rows.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Writing Agent | The producer (`agent_id` in `agents`) credited on `policies` who earns commission upon cash settlement. |
| Collected Premium | Cash settled in `premium_payments` and `customer_remittances` applied against `invoices`; uncollected billed premium does not earn commission. |
| Commission Statement | Monthly reconciliation record in `commission_statements`, keyed uniquely by (`agent_id`, `statement_month`, `line_of_business`). |
| Lockbox Remittance | Customer payment recorded in `customer_remittances` and allocated to open `invoices` via FIFO rules. |

## 2. Commission Formulas & Cash Application Rules

- **Earned Commission (Personal Auto)** = Collected Premium × `0.12` (12%) WHERE `line_of_business = 'AUTO'`.
- **Earned Commission (Homeowners)** = Collected Premium × `0.15` (15%) WHERE `line_of_business = 'HOMEOWNERS'`.
- **Statement Aggregation** = Monthly sum of earned commission per (`agent_id`, `statement_month`, `line_of_business`) posted to `commission_statements`.
- **FIFO Cash Application** = Lockbox funds in `customer_remittances` apply to open `invoices` ordered by oldest `effective_date` ascending; for tied `effective_date` values, `'AUTO'` invoices are settled in full before `'HOMEOWNERS'`.

## 3. Line of Business Encodings

| Stored value | Meaning | Baseline Commission Rate | FIFO Tie-Breaker Priority | Counts toward commission |
| --- | --- | --- | --- | --- |
| `'AUTO'` | Personal Auto | `0.12` (12%) | 1 (First) | Yes, upon cash settlement |
| `'HOMEOWNERS'` | Homeowners | `0.15` (15%) | 2 (Second) | Yes, upon cash settlement |

## 4. Reporting Caveats

- Commission is strictly cash-basis: accrue only when `premium_payments` or `customer_remittances` settle an invoice, never on `invoices` issuance or `policy_endorsements` creation alone.
- Partial lockbox remittances split across same-date `'AUTO'` and `'HOMEOWNERS'` invoices must exhaust the `'AUTO'` balance before allocating any cash—or generating `0.15` commission—on `'HOMEOWNERS'`.
- `commission_statements` enforces uniqueness on (`agent_id`, `statement_month`, `line_of_business`); queries joining statements to `agents` or `policies` must include `line_of_business` to prevent fan-out.