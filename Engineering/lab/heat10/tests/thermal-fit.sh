#!/bin/bash
set -eu
# Run in the directory containing build and tests.
flags=()
if [ "${1:-current}" = previous ];then flags=(--cfg previous);fi
mkdir -p audit
cp build/engine.rs build/check-thermal.rs
printf '\ninclude!("../tests/thermal-driver.rs");\n' >> build/check-thermal.rs
rustc -Awarnings -C opt-level=3 "${flags[@]}" build/check-thermal.rs -o audit/thermal-driver
audit/thermal-driver "${2:-audit/points.csv}" >audit/hold.csv
tail -1 audit/hold.csv
