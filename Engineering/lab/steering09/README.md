# Zandvoort driving line experiment

The live 08 A runtime uses the original controller. To replay the candidate, copy the active build directory to a scratch directory called build adjacent to a tests directory, and copy this directory's build and tests files on top. Run node tests/boundary.cjs test.json from their parent. The candidate differs in tarmac.rs, and the compiled engine.wasm is provided. Compare data/q15b-edge.json with data/q16a-edge.json. The 120 Hz counter considers every integration step, while the graph rows are recorded at 20 Hz.
