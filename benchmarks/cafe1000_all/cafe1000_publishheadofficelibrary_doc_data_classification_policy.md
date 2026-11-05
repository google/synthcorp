# Data Classification Policy & Taxonomy Reference

## 1. Classification Terminology

| Term | Definition |
| --- | --- |
| Public | Freely shareable operational data presenting zero regulatory or commercial risk if disclosed. |
| Internal | Standard operational and pipeline data available across all 60 authenticated `user_accounts`. |
| Restricted Corporate | Sensitive corporate terms, lease agreements, and proprietary formulas restricted by business role. |
| Restricted | High-liability PII, PCI, or payroll data subject to statutory controls, encryption, and audit tracking. |

## 2. Classification Tiers & Security Controls

| Tier Code | Classification Level | Applies To / Scope | Masking Required |
| --- | --- | --- | --- |
| `PUB` | Public | 16 `menu_items`, 4 `menu_lines`, published price lists. | No |
| `INT` | Internal | Operational inventory, 18 `data_pipelines`, 54 `dataset_registry` rows. | No |
| `CNF` | Restricted Corporate | 40 `contracts`, 26 `leases`, 12 `franchise_agreements`, wholesale terms. | Conditional |
| `RST` | Restricted (PII/PCI) | 1,200 `web_customers`, 800 `loyalty_members`, 112 `employees`, 480 `gift_cards`. | Yes |

## 3. Metrics & Monitoring Formulas

- **PII Exposure Count** = COUNT(DISTINCT `dataset_registry.dataset_id`) WHERE `classification_tier = 'RST'` AND `is_encrypted = 0`. Threshold: strictly 0.
- **Role Entitlement Density** = COUNT(`user_accounts.id`) assigned to `CNF`/`RST` tiers ÷ 60 total user accounts across 10 `access_roles`. Target: ≤ 0.20.
- **PCI Terminal Alignment** = COUNT(`pos_terminal_configs.id`) WHERE `pci_mode = 1` ÷ 18 configured register terminals. Target: 1.00 (100%).

## 4. Reporting Caveats

- As of 2026-08-01 05:00:00, all 54 registered datasets default to `RST` if `classification_tier` is null or unassigned.
- Queries referencing 1,200 `web_customers` or 800 `loyalty_members` must mask email and telephone identifiers unless filtering on authorized auditor tokens.
- Register transactions across all 18 POS terminals store tokens only; raw cardholder primary account numbers (PAN) are never persisted in operational tables.
- Entitlement checks evaluate directly against the 10 defined `access_roles`, as `access_grants` currently contains 0 assigned override rows.