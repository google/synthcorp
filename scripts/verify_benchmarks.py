# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Verification script for SynthCorp benchmark estates and datasets."""

import glob
import json
import os
import sqlite3
import sys

def verify_estate(estate_dir: str):
    name = os.path.basename(estate_dir)
    task_file = os.path.join(estate_dir, "task.jsonl")
    benchmark_file = os.path.join(estate_dir, "benchmark.jsonl")
    catalog_file = os.path.join(estate_dir, "catalog.json")
    md_files = glob.glob(os.path.join(estate_dir, "*.md"))
    db_files = glob.glob(os.path.join(estate_dir, "*.db"))

    errors = []
    if not os.path.isfile(task_file):
        errors.append("missing task.jsonl")
    if not os.path.isfile(benchmark_file):
        errors.append("missing benchmark.jsonl")
    if not os.path.isfile(catalog_file):
        errors.append("missing catalog.json")

    n_tasks = 0
    if os.path.isfile(task_file):
        with open(task_file, "r", encoding="utf-8") as fp:
            n_tasks = sum(1 for line in fp if line.strip())

    db_status = "Not downloaded"
    if db_files:
        db_names = [os.path.basename(d) for d in db_files]
        # Verify sqlite connection
        try:
            conn = sqlite3.connect(db_files[0])
            cursor = conn.cursor()
            cursor.execute("SELECT count(*) FROM sqlite_master WHERE type='table';")
            tbl_count = cursor.fetchone()[0]
            conn.close()
            db_status = f"{', '.join(db_names)} ({tbl_count} tables)"
        except Exception as e:
            db_status = f"Error: {e}"

    return {
        "estate": name,
        "tasks": n_tasks,
        "docs": len(md_files),
        "catalog": "Yes" if os.path.isfile(catalog_file) else "No",
        "database": db_status,
        "errors": errors,
    }

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    benchmarks_dir = os.path.join(script_dir, "..", "benchmarks")

    if not os.path.isdir(benchmarks_dir):
        print(f"Error: {benchmarks_dir} directory not found.", file=sys.stderr)
        sys.exit(1)

    estates = sorted([
        os.path.join(benchmarks_dir, d)
        for d in os.listdir(benchmarks_dir)
        if os.path.isdir(os.path.join(benchmarks_dir, d))
    ])

    print("=" * 90)
    print(f"{'Estate':<40} {'Tasks':<8} {'Docs':<8} {'Catalog':<10} {'Database'}")
    print("=" * 90)

    total_tasks = 0
    total_docs = 0
    all_ok = True

    for estate in estates:
        res = verify_estate(estate)
        total_tasks += res["tasks"]
        total_docs += res["docs"]
        if res["errors"]:
            all_ok = False
        print(f"{res['estate']:<40} {res['tasks']:<8} {res['docs']:<8} {res['catalog']:<10} {res['database']}")

    print("=" * 90)
    print(f"Total: {len(estates)} estates | {total_tasks} tasks | {total_docs} enterprise documents")
    print("=" * 90)

    if not all_ok:
        sys.exit(1)

if __name__ == "__main__":
    main()
