# Commercial Lease Abstract: Location s14

Lease record 14 of 26 for pipeline location s14, affiliated with 1 of 4 landlords across 26 total commercial properties.

## 1. Terminology

| Term | Definition |
| --- | --- |
| Permitted Use | Retail operation of specialty café, espresso service, and packaged whole-bean sales. |
| TI Allowance | Landlord-funded tenant improvement credit disbursed against certified contractor billings. |
| Delivery Date | Date possession transfers to tenant for commencement of tenant build-out. |
| Rent Commencement | Date base rent obligations begin, defined as the earlier of 90 days post-delivery or store opening. |

## 2. Bespoke Metrics

- **Average Property Commitment**: Portfolio average across all 26 properties is $1,744.23 against a total commitment of $45,350.00, derived from `properties.gross_amount`.
- **Tenant Allowance Burn**: SUM(`ti_reimbursements_drawn`) ÷ `ti_allowance_granted`; variance exceeding 1.00 requires supplemental capex approval.
- **Delivery to Commencement Window**: DATEDIFF(`rent_commencement_date`, `possession_date`); flagged if > 90 days.

## 3. Status Encodings

| Stored value | Meaning | Counts as active pipeline |
| --- | --- | --- |
| `EXECUTED` | Binding lease executed; site in pre-delivery or build-out stage (includes s14). | Yes |
| `COMMENCED` | Space delivered, rent obligations active across operational stores (20 stores open). | Yes |
| `PENDING_APPROVAL` | Draft agreement pending legal entity execution. | No |
| `EXPIRED` | Lease terminated or superseded. | No |

## 4. Reporting Caveats

- Pipeline location s14 is tracked among 26 leases spanning execution dates 2025-01-01 through 2026-01-01; 20 stores currently operate.
- Portfolio landlord concentration is limited to 4 distinct landlord entities managing all 26 leases.
- Store hours and build-out milestone tracking tables currently hold 0 records; dates must be derived from `leases` directly.
- Financial figures for property commitments reflect baseline contractual amounts ($45,350.00 total) excluding auxiliary CAM charges.