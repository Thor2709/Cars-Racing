#!/bin/sh
# Bake the far-field responses with a native build of the same solver.
set -eu
cd "$(dirname "$0")"
scratch=$(mktemp -d)
trap 'rm -f "$scratch/compiler" "$scratch/bank.bin" "$scratch/audio.wasm"; rmdir "$scratch"' EXIT
rustc --edition=2021 --cfg make_voice_bank -C opt-level=3 acoustics.rs -o "$scratch/compiler"
"$scratch/compiler" "$scratch/bank.bin"
cp "$scratch/bank.bin" voice-bank.new
mv voice-bank.new voice-bank.bin
rustc --edition=2021 --crate-type cdylib -C opt-level=3 -C strip=symbols -C panic=abort --target wasm32-unknown-unknown acoustics.rs -o "$scratch/audio.wasm"
cp "$scratch/audio.wasm" acoustics.new
mv acoustics.new acoustics.wasm
