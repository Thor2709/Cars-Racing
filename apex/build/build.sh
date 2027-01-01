#!/bin/sh
set -eu
node production.cjs
node lamp-shapes.cjs
rustc -C opt-level=3 -C strip=symbols --target wasm32-unknown-unknown --crate-type cdylib engine.rs -o engine.wasm
sh build-sound.sh
node test.cjs
node bundle.cjs
