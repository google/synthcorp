# Head Office Leadership and Reporting Hierarchy

## Terminology

| Term | Definition |
| --- | --- |
| Executive Division | Tier-1 operating department reporting to C-suite: Retail Operations, Supply Chain, Finance, Technology, or Legal. |
| Cost Center | Budgetary accounting unit mapped to head office functions; 4 active records in `cost_centers`. |
| Legal Entity | Registered operating body; exactly 3 corporate entities recorded in `legal_entities`. |
| Job Role | Standardized organizational position specification; 6 defined roles in `job_roles`. |

## Metrics & Thresholds

- **Department Headcount Allocation** = COUNT(`employee_id`) from `employees` (112 active records across 112 `employee_job_roles` assignments).
- **Hardware Asset Allocation Rate** = COUNT(`asset_id`) in `it_assets` (78 total assets) ÷ COUNT(`employee_id`) in `employees` (112 total employees).
- **Insurance Coverage per Policy** = SUM(`amount`) ÷ COUNT(`policy_id`) from `insurance_policies` ($22,500,000.00 total across 6 policies, averaging $3,750,000.00).
- **Department Budget Utilization Baseline** = SUM(`amount`) from `budget_lines` (4 records totaling $40,000.00, averaging $10,000.00 per line).

## Department Scope and Structure

| Stored value | Department Line | Direct Operational Scope | Counts toward corporate headcount |
| --- | --- | --- | --- |
| `RETAIL_OPS` | Retail Operations | 20 stores, 6 districts, 3 regions | Yes |
| `SUPPLY_CHAIN` | Supply Chain | 1 DC location, 6 DC zones, 4 fleet vehicles | Yes |
| `FINANCE` | Finance & Treasury | 4 cost centers, 1 bank account, 2 loans | Yes |
| `TECHNOLOGY` | IT & Data Services | 18 data pipelines, 78 IT assets, 60 user accounts | Yes |
| `LEGAL` | Legal & Corporate Governance | 40 contracts, 3 legal entities, 6 insurance policies | Yes |

## Reporting Caveats

- Table `org_units` contains 0 rows; organizational hierarchy must be derived by joining `employees` to `job_roles` (6 rows) and `cost_centers` (4 rows).
- Head office oversees 1 company (`companies`), 2 brand units (`brands`), and 3 legal entities (`legal_entities`); cross-entity metrics require consolidation.
- Retail Operations encompasses 20 stores across 6 districts and 3 regions, alongside 12 executed franchise agreements (`franchise_agreements`).
- Technology systems govern 60 user accounts across 10 distinct security profiles in `access_roles`.