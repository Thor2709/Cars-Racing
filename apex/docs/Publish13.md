# Publish the tested Apex Run 13 A build

**The web package is ready. A new live deployment is unconfirmed.** The previous delivery record identifies the private [Apex Run game](https://apex-run-zandvoort.givingsun2048.chatgpt.site) as Sites version 13, game checkpoint **12 A**. These two numbering systems advance independently. Look for **13 A** in the new game's page title and HTML metadata.

## Request for a session with Sites access

> Update the existing private Apex Run Zandvoort project using the contents of the [verified 13 A website ZIP](https://codeload.github.com/Thor2709/Cars-Racing/zip/refs/tags/13a-site). Publish the contents of its one enclosing folder with index.html at the serving root. Keep the current access setting, domain, existing project configuration and web cutoff. Verify the deployed checkpoint, startup and a race. Return the deployment version, exact URL and evidence. Record that receipt in the Cars-Racing repository.

## What to deploy

| Item | Value |
|---|---|
| Upstream | [Thor2709/Cars-Racing, tag 13a-site](https://github.com/Thor2709/Cars-Racing/tree/13a-site) |
| GitHub source commit for the web files | `1a86544aeddcc2dce01d7ca9216b75c4222ebc82` |
| Unwrapped Git tree | `d7770297e9e4a754c3d79db2352de2b097c813d1` |
| Payload | 101 static files, 237,668,783 bytes including 98 startup payloads |
| Entry | `index.html` at root, with `game.js`, `launch.js`, `decode-worker.js`, `transport.wasm.gz.bin`, `licences.txt`, `assets/` and `masters/` alongside it |
| Access window | The web launcher checks 30 January 2027 at 23:00 UTC, midnight in Amsterdam. Offline files have no cutoff. |

## Deployment and verification

1. Open the existing project using the connected Sites tools. Confirm the current domain, access policy, last successful version and revision. Preserve a rollback point. The tag above identifies a GitHub package. It does not identify a Sites project.
2. Verify the ZIP before making changes. From `apex/` in a source checkout run `python3 tools/verify13.py site /path/to/13a-site.zip`. The [manifest](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Downloads13.json) holds the SHA-256 of every uncompressed file. A correct result reads “13 A site verified. 101 files match.”
3. Unpack into a clean staging directory. For a GitHub ZIP, enter the enclosing directory first. When working in the existing project checkout preserve `.openai/hosting.json`, Git metadata and unrelated project settings. Replace the old served game files as a set. Never upload the repository, the full download bundle or the offline pair as the website. Ensure the host can serve the binary resources without automatic transformation.
4. Use the project's normal Sites checkpoint and publish actions. If a large Git transfer needs batching, examine `tools/stage-site-assets.py` in the source repository. Its preconditions concern a separate, clean `apex-zandvoort` checkout with the verified project and an existing remote history. That helper alone does not publish anything.
5. Wait for the deployment receipt. From an authorized browser open the returned URL in a fresh session. Check the HTML meta tag `apex-checkpoint` equals `13 A`, allow the final master to finish loading and confirm all 17 cars. Check a 4K selection, switch weather, start Auto, finish a lap and return to the garage. Inspect requests for stale assets, failed packets, redirects to sign-in and load errors. The [local acceptance record](https://github.com/Thor2709/Cars-Racing/blob/main/apex/docs/Startup13Check.json) gives the expected progress and coverage.
6. If the staged or deployed revision mismatches, retain or restore the last working version. On success record the Sites revision, version, UTC time, URL, private access, checkpoint and checks in the release notes. Label the play link 13 A only after this verification.

The build session could publish to GitHub. Its app list had no Sites deployment actions or linked project checkout. A local preview or an uploaded ZIP is insufficient evidence for changing the live version label.
