# External Auditor AR Balance Confirmation Memorandum

Snapshot date: `2026-08-12 19:00:00` (`as_of_date = '2026-08-12'`). Covers 12 sampled customer accounts in `tabAudit_Confirmation` tested against the 930-row frozen audit snapshot (`$7,123,400.10` gross volume, `2026-04-03` to `2026-08-12`).

## 1. Terminology

| Term | Definition |
| --- | --- |
| AR ledger for audit purposes | Informal business reference to `tabSales_Invoice_audit_snapshot`, a frozen point-in-time snapshot taken at end of day (`2026-08-12 19:00:00`) for external auditor testing. |
| Live operational receivables | Active AR ledger tracked in `tabSales_Invoice` (930 rows), which continues to receive post-snapshot cash applications and adjustments. |
| Confirmation sample | The 12 customer records stored in `tabAudit_Confirmation` sent at `2026-08-12 19:00:00`. |

## 2. Confirmation Sample (`tabAudit_Confirmation`)

| `confirmation_id` | `customer_id` | `customer_name` | `sales_region` | `confirmed_balance` (EUR) | `response_status` | `frozen_open_invoice_count` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 45 | Schiphol Air Cargo Handling B.V. | France & Benelux | 70964.09 | `Pending` | 12 |
| 2 | 30 | Great Lakes Bulk Carriers Ltd. | Americas | 110864.68 | `Confirmed` | 13 |
| 3 | 25 | Adriatica Spedizioni Marittime S.r.l. | Rest of Europe | 184283.62 | `Confirmed` | 12 |
| 4 | 12 | Vistula Cargo Sp. z o.o. | Rest of Europe | 56356.18 | `Confirmed` | 12 |
| 5 | 22 | Busan Pacific Shipping & Logistics Ltd. | Asia-Pacific | 53980.85 | `Confirmed` | 12 |
| 6 | 3 | AlpenCargo Logistik AG | DACH | 38926.57 | `Confirmed` | 11 |
| 7 | 16 | Atlântico Sul Logística Integrada S.A. | Americas | 138902.60 | `Confirmed` | 15 |
| 8 | 7 | DonauFracht Speditions GmbH | DACH | 86360.38 | `Pending` | 14 |
| 9 | 34 | Merlion Strait Container Lines Pte. Ltd. | Asia-Pacific | 157955.21 | `Confirmed` | 17 |
| 10 | 48 | Lone Star Gulf Coast Terminals Corp. | Americas | 134354.31 | `Confirmed` | 10 |
| 11 | 46 | Süddeutsche Kontraktlogistik SE | DACH | 46263.64 | `Confirmed` | 9 |
| 12 | 49 | Helvetia Rheinhafen Logistik AG | DACH | 124111.66 | `Confirmed` | 10 |

## 3. Status Encodings

| Stored value | Meaning | Counts as verified audit evidence |
| --- | --- | --- |
| `Confirmed` | Customer verified balance as of `2026-08-12 19:00:00` (10 customers). | Yes |
| `Pending` | Confirmation sent `2026-08-12 19:00:00`; awaiting reply (2 customers). | No |

## 4. Reporting Caveats

- Reconcile `tabAudit_Confirmation.confirmed_balance` and `frozen_open_invoice_count` strictly against `tabSales_Invoice_audit_snapshot`, never against live `tabSales_Invoice`.
- Do not use `tabAR_Aging_Snapshot` (50 rows, `$5,322,839.80`) for audit confirmation tie-outs; it is frozen as of `2026-08-07`, five days prior to the `2026-08-12` confirmation cutoff.