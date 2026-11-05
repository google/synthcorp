# IT Acceptable Use and Access Policy Reference

Operational baseline as of 2026-08-01 05:00:00 across 20 stores, 18 registers, 78 IT assets, and 60 user accounts.

## Terminology

| Term | Definition |
| --- | --- |
| Terminal Config | Record in `pos_terminal_configs` assigning device profiles to 18 active registers. |
| Access Role | RBAC role definition in `access_roles` (10 total roles cataloged). |
| Privileged User | Account in `user_accounts` granted elevated store or enterprise administrative permissions. |
| Software Release | Baseline build in `pos_software_versions` (2 active release tracks). |

## Access Metrics and Thresholds

- **MFA Enforcement Rate** = COUNT(`user_accounts` with MFA enabled) ÷ COUNT(`user_accounts`). Required threshold is 1.00 (100%) across all 60 user accounts.
- **Terminal Config Concurrency** = COUNT(`pos_terminal_configs`) ÷ COUNT(`registers`). Threshold is exactly 1.00 (18 configurations for 18 deployed registers).
- **IT Asset Allocation Ceiling** = COUNT(`it_assets`) per store location; maximum allowable deployment is 4 hardware units per store across 20 stores (78 enterprise assets tracked total).
- **Software Version Parity** = COUNT(DISTINCT `pos_software_versions`). Must not exceed 2 concurrent release versions in production.

## System Role and Asset Encodings

| Stored value | Meaning | Access Scope |
| --- | --- | --- |
| `pos_terminal_configs` | Approved POS endpoint parameter profile. | Store POS terminals (18 rows). |
| `pos_software_versions` | Validated POS runtime binary version. | Storewide deployment (2 rows). |
| `access_roles` | Granular permission set for enterprise and store apps. | Systemwide (10 roles). |
| `user_accounts` | Provisioned digital identity for staff and operations. | Enterprise/Store (60 accounts). |

## Reporting Caveats

- `access_grants` and `access_reviews` contain 0 rows; permission audits must join `user_accounts` directly to `access_roles`.
- Network monitoring tables (`network_devices`, `service_desk_tickets`) currently hold 0 rows; log-based perimeter telemetry is unpopulated.
- POS software rollout tracking started at 2026-08-01 02:00:00; versions prior to this timestamp are not captured in `pos_software_versions`.
- Terminal config updates apply to the 18 active registers across America/Los_Angeles operating store units.