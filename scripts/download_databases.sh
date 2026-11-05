#!/bin/bash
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

set -euo pipefail

RELEASE_TAG="v1.0.0"
ASSET_NAME="synthcorp_databases_${RELEASE_TAG}.tar.gz"
DOWNLOAD_URL="https://github.com/google/synthcorp/releases/download/${RELEASE_TAG}/${ASSET_NAME}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
BENCHMARKS_DIR="$REPO_ROOT/benchmarks"

echo "=== SynthCorp Database Downloader (${RELEASE_TAG}) ==="
echo "Downloading database package from: $DOWNLOAD_URL"

TMP_DIR="$(mktemp -d /tmp/synthcorp_db_XXXXXX)"
ARCHIVE_PATH="$TMP_DIR/$ASSET_NAME"

cleanup() {
  rm -rf "$TMP_DIR"
}
trap cleanup EXIT

if command -v curl >/dev/null 2>&1; then
  curl -L -f --progress-bar "$DOWNLOAD_URL" -o "$ARCHIVE_PATH"
elif command -v wget >/dev/null 2>&1; then
  wget --show-progress -O "$ARCHIVE_PATH" "$DOWNLOAD_URL"
else
  echo "Error: Neither curl nor wget is installed." >&2
  exit 1
fi

echo "Extracting SQLite database files to $BENCHMARKS_DIR..."
tar -xzf "$ARCHIVE_PATH" -C "$TMP_DIR"

for estate_path in "$TMP_DIR/databases"/*; do
  if [ -d "$estate_path" ]; then
    estate_name="$(basename "$estate_path")"
    target_estate_dir="$BENCHMARKS_DIR/$estate_name"
    if [ -d "$target_estate_dir" ]; then
      echo "  -> Installing databases for $estate_name..."
      cp "$estate_path"/*.db "$target_estate_dir/"
    else
      echo "  [Warning] Destination directory $target_estate_dir not found, skipping."
    fi
  fi
done

echo "=== All SQLite database files installed successfully ==="
