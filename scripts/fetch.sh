#!/bin/sh
# Download every FDIC-recorded bank failure and assistance transaction (since 1934) into archive/raw/failures.json
# (not committed). FDIC BankFind Suite API, no key.
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive/raw
curl -sSf -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" \
  -o archive/raw/failures.json "https://api.fdic.gov/banks/failures?limit=10000&format=json&sort_by=FAILDATE&sort_order=ASC"
