# Three lossless trials · First 06 pack

All comparisons use the **same 15 test vehicles** with the 06 body revisions for the eight supplied models and the BMW. The reference is the 05 codec applied to those new files. This isolates the method from the cost of the added detail. The first numbers are model transfers only. The total for the site, startup, full grid, offline build and checkpoint ZIP still needs measurement on the release build.

| Stored bytes | 15 race models | 15 detailed models |
|---|---:|---:|
| Input GLBs | 91,205,828 | 361,913,364 |
| Previous encoding | 37,173,563 | 137,987,067 |
| 1 · Best literal settings per geometry block | 37,037,706 | 137,827,433 |
| 2 · Predict the last normal component | 35,885,913 | 133,391,774 |
| 3 · Choose a reversible predictor per column | 35,766,940 | 132,514,855 |
| Smallest complete files verified by the runtime decoder | **35,758,863** | **132,500,260** |

**6,901,507 bytes saved** across both sets, or 3.94% of the previous transfers on the same geometry. The current goal of ten to twenty times smaller has not been reached. Even the image blocks carried in these exact buffers take 65,600,548 bytes. The comparison does not reduce resolution, delay any downloads, change the existing race quantisation or substitute the lighter race car for a detailed master.

The [full ledger](Transfer06First.json) records input and archive hashes, individual sizes and the retained mode. The initial settings trial covered five LZMA2 configurations on each of 30 geometry blocks and verified the expanded inputs with liblzma. The second method estimates the remaining normal direction using the other two components, then transmits the exact residual, including the sign of zero. The third also chooses between the previous coding, raw words, second differences, XOR and a sampled repeating stride. A quick deflate estimate can lose on the actual LZMA2 output, so the smallest verified file wins individually. Each of the baseline, second and third archives went through the same WebAssembly and JavaScript runtime decoder in Node and matched the input bytes. The best literal-only settings remain experimental. Default publishing is unchanged at this point.

For reproduction use `python tests/stage06.py`, the native trackpack utility and the same transport build as 05. Set APEX_PACKED to dev/game06/packed under this project and APEX_CANDIDATE to 1. Run `node tests/storage06.cjs label both` with APEX_STORAGE_PASS set to 3, 6 and 8. Pass 3 retains the previous detailed stream. Set APEX_CODEC_CACHE to the same location for each run. Use `python tests/literals06.py literal label` on the stage 3 cache. The recorded run was split by fleet and model quality as specified in tests/transfer06.py. Before publishing, check the new formats in Chromium, the end-to-end byte counts, startup, decode time and memory with the entire scene.
