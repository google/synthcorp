# LedgerLine QBO Landing Reference

## Terminology

| Term | Definition |
| --- | --- |
| SyncToken | Optimistic locking version integer tracking entity state across mutations. |
| Landing Table | Raw extract table prefixed with `qbo_` receiving LedgerLine accounting payloads. |
| Entity Ref | ID reference pointing to upstream master entities (`qbo_customer`, `qbo_vendor`). |
| Transaction Split | Detailed line item capturing account, class, department, and tax distributions. |

## Metrics

- **Landing Extract Completeness** = SUM(`table_rows`) across all 20 `qbo_` tables; evaluates to 0 rows as of `2026-08-01 04:00:00`.
- **Account Mirror Gap** = COUNT(`gl_accounts.id`) − COUNT(`qbo_account.id`); currently evaluates to 32 (32 internal accounts vs 0 landing).
- **Journal Balance Variance** = ABS(SUM(`qbo_journal_entry_line.debit_amount`) − SUM(`qbo_journal_entry_line.credit_amount`)); operational threshold is strictly 0.00.

## Status Encodings

| Stored value | Meaning | Counts toward sync |
| --- | --- | --- |
| `SYNCED` | Entity mirrored; upstream `sync_token` matches landing state. | Yes |
| `PENDING` | Payload staged in landing buffer; awaiting validation. | No |
| `CONFLICT` | Version mismatch; upstream `sync_token` incremented concurrently. | No |
| `VOIDED` | Invalidation tombstone; retained for audit lineage. | No |

## Reporting Caveats

- All 20 `qbo_*` landing tables contain 0 rows at `2026-08-01 04:00:00` despite 58 total executed transactions in the operational database.
- Upstream ledger reconciliations must map internal master data from `gl_accounts` (32 rows) once `qbo_account` ingestion begins.
- Child line tables (`qbo_invoice_line`, `qbo_bill_line`, `qbo_journal_entry_line`, `qbo_deposit_line`) lack standalone status flags and inherit validity from parent header headers.
- Multi-segment reporting depends on `qbo_class` and `qbo_department` entity references; both tables currently sit at 0 rows.