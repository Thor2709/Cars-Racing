# Cars Racing · Apex Run

Drive a surveyed reconstruction of Circuit Zandvoort in a browser. Three.js draws the track, vehicles and lighting. A Rust/WebAssembly simulation runs the race at 120 fixed steps per second.

![Race-week paddock seen from the infield](apex/media/track/01-paddock.jpg)

## Play

Use a current browser with WebGL 2 and hardware acceleration. From `apex/build`, run these commands with a current Node.js LTS release.

```sh
npm ci
node bundle.cjs
```

Open the generated `play.html` in a local browser. The build includes the textures, eight race models, track and WebAssembly module. No runtime CDN, account or server is required for this edition. Select a car, open **Inspect car** or start a race. Open **?** in the game for controls. For a sharper inspection use **Load 4K** with the files from `apex/cars/output`.

To generate a static web directory, run `node site.cjs dist` from the same folder and serve `dist` over HTTP. To recompile the simulator, install Rust stable and run the following in `apex/build`.

```sh
rustup target add wasm32-unknown-unknown
sh build.sh
```

## Review

- [Development report and open work](apex/docs/Development.md)
- [Data, model credits and reproduction notes](apex/docs/Sources.md)
- [Matched-camera comparisons](apex/media/film)
- [In-game circuit images](apex/media/track)
- [Silhouette measurements and outline overlays](apex/show/report)
- [Car construction and material scripts](apex/cars/src)
- [Rust simulation and Three.js runtime](apex/build)
- [Circuit authoring tools](apex/track)

![Direct studio comparison of the supplied DJ model with the new version](apex/media/film/02%20DJ%20-%20Before%20and%20after.jpg)

This is a fan prototype. The original model files, characters, trademarks and third-party material have separate rights. See [credits](apex/build/models/credits.json) and the source report before redistribution. No affiliation with the film studio, track operator, event promoter, sponsors or vehicle manufacturers is implied.

## Night sky and light controls

Use **T** or the time button to switch between Day, Sunset, Night and Dawn. On the grid, press **N** or select **Sky** to look through the virtual telescope. Select a target, drag to pan or scroll to zoom. Use **H** for a clean view and **Esc** to return to your car. See [observation credits](apex/build/Sky-LICENSE).

[Download a ready-to-play checkpoint](https://github.com/Thor2709/Cars-Racing/releases). Choose **Source code (zip)** under the desired release. Extract it, then open **ThreeJS/play.html**. The repository's main branch contains the authoring work and source data. The individual release tags contain the runnable project snapshots.


## Visual review

![Turn one, photo and two development builds](apex/media/track/03/01-Tarzan-comparison.jpg)

Compare the [view above the garages](apex/media/track/03/02-Gerlach-comparison.jpg) and [individual game frames](apex/media/track/03). The [studio sets](apex/show/full) contain 1,152 4K views. Folders 0 to 7 hold Boost, DJ, Wingo, Snot Rod, Lightning McQueen, Sally, Doc Hudson and The King in that order. Open matching filenames in Original, Workshop and Current to compare the same angle across three stages. The [development report](apex/docs/Development.md) explains how the car outlines and camera fits were measured and where they still differ.


[Download the eight-car comparison viewer](https://raw.githubusercontent.com/Thor2709/Cars-Racing/main/apex/show/Geometry.html) and open the saved HTML in your browser. Switch between the supplied mesh, the earlier revision and the current shape. The viewer uses smaller copies of the 4K renders for comparison on phones and desktops.
