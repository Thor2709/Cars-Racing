# All downloads before the garage

**Released 06 G** · [All 17 cars in both modes](Full06.json) · [Performance](Bench06.json) · [Race tests](Laps06G.json)

The 06 G run served 100 files totalling 235,616,619 bytes, with 97 payload checks. I withheld part of the Holden master. The garage waited for the final file and then opened. I disconnected the browser, tested the two detail levels on every car, selected four lighting presets, used Sky and ran a complete race. The browser requested no additional resources. Chromium emitted 16 early abort notifications during loading. The server completed all 100 transfers, the browser confirmed all 97 payloads and opened every model. This test used a local server with the exact directory sent to Sites.

## Earlier 15-car run

Workshop 06 F · 1 January 2027 · [Turn 9 study](TurnNine06.md) · [Packager](../build/site.cjs) · [Launcher](../build/initial.cjs) · [Browser check](../tests/startup06.cjs)

The owner requested a single up-front download phase for every game asset. This supersedes earlier plans for fetching selected 4K models, staged grid downloads and optional sky transfers. The change applies across the web edition including future cars and sound files.

| 05 launcher | 06 test build |
| --- | --- |
| ![Original scene progress](../media/track/06/nine/startup05.png) | ![All files requested before the menu](../media/track/06/nine/startup06.png) |

The first screen only counted the early scene. The second includes the full asset pack. Both screenshots hold a file open to show how the launcher behaves. They were captured at different points in the transfer.

## What happens during launch

1. The web edition checks the site window. Both font files are already in the HTML. It requests the game code and the entire list of assets concurrently. The browser still controls connection limits.
2. The download count covers all circuit data, ground and tyre tables, textures, vehicles at both detail settings, four skies, decoder, worker, licence notices and catalogue. Engine and tyre sound synthesis runs locally. There are no remote sample requests. Future file-backed sounds must pass through the same build list.
3. The launcher counts the bytes actually read. It checks each file's length, and verifies SHA-256 in a secure context. An interrupted or invalid transfer can retry twice before the page offers a restart. Each failed attempt's partial bytes are removed from the tally.
4. The game opens only after the list is complete, the essential data has been decoded and every detailed model block is present. Images use local object URLs. Standard and detailed cars can only read their original packets from memory. The garage has no network fallback. The current 4K model is decoded locally on selection. Releasing GPU resources frees room for other cars without dropping the original packets.
5. Changing time of day, entering the sky view, selecting a race grid and starting a race use local resources. A reload or new visit starts a fresh launch. The browser may reuse unchanged content from its HTTP cache.

## Transfer evidence

This F test build uses the 15 established game cars and the new circuit and lighting. The 17-car candidate is a separate integration step. File sizes are decimal megabytes before server-side HTTP compression. They exclude headers, TLS traffic and unrelated hosting resources.

| Local server | Files | Bytes |
| --- | ---: | ---: |
| HTML including embedded fonts, launcher and game program | 3 | 1,237,000 |
| Game asset list | 90 | 201,270,931 |
| Whole test site | 93 | 202,507,931 |

The detailed model blocks account for 129,887,159 bytes. They restore 345,324,572 bytes of source GLBs. This shifts traffic to the start of a session and increases the memory needed by the tab. It does not count as a compression saving. The [three physical compression trials](Transfer06First.md) are reported separately.

The test server deliberately holds the last block of the final car. The loader remains at 89/90 and the garage stays locked. After release, the server completed 93 writes. The browser observed 93 successful GET responses. The launcher verified 90 distinct packet hashes. The initial browser diagnostic also reported 16 aborted network events including the clock HEAD. The harness keeps the events, verifies the response set and hashes, and fails on any extra GET or any attempted web request after the garage opens. It then disconnects the browser context before testing every race and original model, time of day and a mixed-grid lap. The [complete disconnected run](Startup06Check.json) passed. It opened all 15 cars at both detail levels, switched between all four time settings, entered the night sky viewer, and finished an eight-car race with zero attempts to access the web after the garage opened. The browser used 21,940 real 120 Hz WebAssembly ticks. The harness advanced the simulation directly with scene updates at intervals, so the test does not measure the rendering frame rate.

A first production test caught a geometry table mismatch after minification. The paddock was using JavaScript function names as labels. The corrected code uses fixed identifiers. A minified replay now matches all 277 lighting groups, including 88,046 spectators. Six boundary tests around 30 January 2027 at 23:00 UTC also pass. This clock is a browser check. The downloadable offline build has no expiry.

## Reproduction

Build to a new empty folder from the apex directory. A production package includes the master GLBs or previously verified blocks. The launcher fails the build if any vehicle lacks either size.

```sh
node build/site.cjs /tmp/apex-startup
node tests/hosted.cjs /tmp/apex-startup
node tests/window.cjs
node track/access.cjs --check --minify
node tests/startup06.cjs /tmp/apex-startup --save
```

The [live checkpoint](https://apex-run-zandvoort.givingsun2048.chatgpt.site) remains 05 as of this workshop. Before publishing, repeat the transfer and offline exercise against the actual release payload. Keep the complete Three.js ZIP in Drive and include the live link in the report.
