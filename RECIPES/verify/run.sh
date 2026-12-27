#!/bin/sh
# Verify every recipe example compiles and runs. Caps per fleet standing rules.
set -eu
cd "$(dirname "$0")"
export CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-2}" CARGO_NET_GIT_FETCH_WITH_CLI=true
for f in src/bin/*.rs; do
  name=$(basename "$f" .rs)
  echo "== $name"
  cargo run --quiet --locked --bin "$name"
done
echo "ALL RECIPES OK"
