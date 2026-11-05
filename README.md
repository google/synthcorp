# SynthCorp: Enterprise Data Estates & Data Agent Evaluation Benchmarks

**SynthCorp** is a platform for creating customizable corporate data estates and verified evaluation benchmarks for data agents. Given a concise business scenario, target complexity dimensions, and simulation instructions, SynthCorp simulates how business events produce and modify corporate data over a shared virtual calendar.

This repository hosts the **7 corporate data estates** and **256 verified evaluation benchmark tasks** evaluated in the research paper:

> **SynthCorp: A Platform for Creating Benchmarks for Data Agents**  
> *Jiani Zhang, Manav Garg, Eugenie Lai, Cheng Zhen, Eva Sharma, Yang Pan, Yaming Lin, Alon Halevy*  
> Google Research & Google Data Cloud

---

## 1. Published Benchmark Suite Overview

The benchmark suite spans 5 enterprise domains, 1,176 tables, 1,562 enterprise documents, and 256 verified evaluation tasks (155 atomic and 101 composite tasks with executable gold programs derived by construction):

| Benchmark Estate | Directory (`benchmarks/`) | Domain & Scenario | Complexities Realized | Horizon | Tables | Rows | Documents | Tasks (Atomic / Comp.) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Retail-10** | `cafe10_sd` | Specialty coffee shop with counter sales & menu cutover | Schema Drift | 14 days | 33 | 12.7K | 11 | 38 (23 / 15) |
| **Retail-100** | `cafe100_sd` | Coffee business with 14 back-office subsystems | Schema Drift | 14 days | 272 | 30.5K | 104 | 32 (23 / 9) |
| **Retail-1000** | `cafe1000_all` | 20-store chain, acquired competitor & warehouse | BG, IBR, MG, TR, SD | 28 days | 1.4K | 1.5M | 1.4K | 62 (36 / 26) |
| **Music Store** | `music_ibr` | Digital media store with QA adjustments | Implicit Business Rules | 60 days | 11 | 5.5K | 5 | 28 (17 / 11) |
| **Czech Banking** | `banking_bg` | Financial accounts, credit cards & loans | Business Glossary | 90 days | 8 | 1.1M | 12 | 26 (16 / 10) |
| **Global Logistics**| `logistics_tr_mg` | Multi-entity freight logistics & ERP | Table Redundancy, Multi-Granularity | 180 days | 28 | 18.2K | 18 | 19 (10 / 9) |
| **Insurance Claims**| `insurance_ibr_mg_sd`| Property & casualty carrier claims | Schema Drift, Implicit Business Rules, Multi-Granularity | 120 days | 18 | 42.1K | 17 | 53 (27 / 26) |

*Complexity acronyms: **BG** = Business Glossary, **IBR** = Implicit Business Rules, **MG** = Multi-Granularity, **TR** = Table Redundancy, **SD** = Schema Drift.*

---

## 2. Estate Structure & Data Organization

The text-based benchmarks, queries, enterprise documents, and schema catalogs are included directly in this repository under `benchmarks/<estate_name>/`:
- **`benchmark.jsonl`**: The benchmark task definitions, question formulations, target complexity dimensions, and audited executable gold SQL programs.
- **`task.jsonl`**: Standard input questions and task IDs for agent evaluation runs.
- **`catalog.json`**: Data catalog and schema metadata describing tables, columns, types, and summary profiles.
- **`*.md`**: Enterprise unstructured documents (memos, policies, standard operating procedures, meeting transcripts, and business glossaries).

The relational SQLite databases (`*.db`) representing the underlying data warehouses are distributed via GitHub Releases.

---

## 3. Quickstart & Downloading the Databases

### Step 1: Download the SQLite Data Warehouses
To download and extract the SQLite databases for all 7 benchmark estates:

```bash
chmod +x scripts/download_databases.sh
./scripts/download_databases.sh
```

This will download `synthcorp_databases_v1.0.0.tar.gz` from the official release asset and unpack each `.db` file into its corresponding `benchmarks/<estate_name>/` folder.

### Step 2: Verify the Datasets
Verify the integrity of all estates and database tables:

```bash
python3 scripts/verify_benchmarks.py
```

---

## 4. Security and Vulnerability Reporting

This project is eligible for the [Google Open Source Software Vulnerability Rewards Program (OSS VRP)](https://bughunters.google.com/about/rules/6521324365447168/google-open-source-software-vulnerability-reward-program-rules). If you believe you have found a security vulnerability, please report it through the [Google Bug Hunters program](https://bughunters.google.com/).

---

## 5. Citation

If you use SynthCorp data estates or benchmarks in your research, please cite:

```bibtex
@article{zhang2026synthcorp,
  title={SynthCorp: A Platform for Creating Benchmarks for Data Agents},
  author={Zhang, Jiani and Garg, Manav and Lai, Eugenie and Zhen, Cheng and Sharma, Eva and Pan, Yang and Lin, Yaming and Halevy, Alon},
  year={2026}
}
```

---

## 6. Disclaimer

This is not an officially supported Google product.

---

## 7. License

This project is licensed under the Apache License, Version 2.0 - see the [LICENSE](LICENSE) file for details.
EOF