# Zandvoort • The grid and Tarzanbocht

Workshop 06 · 1 January 2027 · The private site still serves [checkpoint 05](https://github.com/Thor2709/Cars-Racing/releases/tag/checkpoint-05).

[Side by side](../media/updates/2027-01-01-0446-17.jpg) · [Photographic index](CircuitLibrary06.json) · [Camera positions](Straight06Cameras.json) · [Landmark checks](Straight06Study.json) · [Second photograph](Straight06Transfer.json)

![Revised game seen from above turn one](../media/track/06/straight/tarzan-06.jpg)

## What the photographs changed

In the earlier scene the observation wheel disappeared from this lens. The large stand looked flat from below. The start lights obscured the artwork across the track. The reference set also revealed repeated blocks of colour along the spectator barrier, an overly uniform verge, and a lack of the long streaks that drivers leave when braking for Turn 1.

| View in the game | Earlier | Current |
|---|---|---|
| Tarzanbocht looking towards the grid | [05](../media/track/06/straight/tarzan-05.jpg) | [06](../media/track/06/straight/tarzan-06.jpg) |
| Low view along the left side | [05](../media/track/06/straight/gantry-05.jpg) | [06](../media/track/06/straight/gantry-06.jpg) |
| Roof across the grid | [05](../media/track/06/straight/seat-05.jpg) | [06](../media/track/06/straight/seat-06.jpg) |
| Signal bridge | [05](../media/track/06/straight/line-05.jpg) | [06](../media/track/06/straight/line-06.jpg) |
| Stand in perspective | [05](../media/track/06/straight/roof-05.jpg) | [06](../media/track/06/straight/roof-06.jpg) |
| Braking for Tarzan | [05](../media/track/06/straight/first-05.jpg) | [06](../media/track/06/straight/first-06.jpg) |
| Aerial from behind Gerlach | [05](../media/track/06/straight/drone-05.jpg) | [06](../media/track/06/straight/drone-06.jpg) |
| Paddock and service road | [05](../media/track/06/straight/paddock-05.jpg) | [06](../media/track/06/straight/paddock-06.jpg) |

Each pair uses the same scene camera, light, instant and 1,740 × 1,158 pixel capture size. The race cars are hidden to expose the circuit. The screenshots come directly from the WebGL game. No artwork was painted onto a screenshot. The extra close views in the comparison use CSS crops. The owner edition includes the photographs between the two game renders.

## Which evidence took precedence

I examined an initial library of 127 files, plus 42 originals of previous images, 126 additional images and 14 other encodings from the event operator. These 309 files include resizes. The [selection](CircuitLibrary06.json) preserves 123 files by digest, 61 from existing work or their replacements and 62 from the expanded search. Thirty-three are at least 3,840 pixels wide, 20 reach 6,000 and 53 have a recorded capture date. A cropped shot may show the same race start as a second file. These counts describe files, not independent camera positions. Upload dates can differ from capture dates.

The selection covers all 14 turns, the pits, hospitality areas, grandstands, the dune edges, the paddock, the approach roads, the coast and the off-track event areas. The small or obstructed images need to be used for the visible subject only. The Masters view has a tree over much of the asphalt. The Dromo images document the work. Temporary paint, people and structures vary by event. They do not control the alignment of the permanent circuit. AHN6, PDOK and 3DBAG retain that role. Studio renders, historic layouts and close portraits are excluded from the fit. The project links the originals in [the source record](Sources.md). Photos used for measurement carry their original rights.

The four YouTube links could not be read in this workspace. No measurements are attributed to those videos.

## The wheel in two photographs

The 2026 visitor diagram places the wheel pictogram much closer to the main grandstand than the wheel appears in several race photos. I retained the diagram as an access guide and used the photographs for this temporary structure. [The first photograph](https://circuit-zandvoort.b-cdn.net/production/Bochten-CMcom-Circuit-Zandvoort-Chris-Schotanus-1_0001_tarzan-bocht-1.jpg) shows the illuminated rim close to the front edge of the blue cantilever. I used the existing fit to road edges, canopy and bridge, checked candidate locations along the camera ray in the terrain mesh, and compared their support footprints to the aerial. At the candidate site the four nearest vertices give a weighted surface estimate of 7.429 m NAP. The nearest vertex is 3.55 m away. A 14.96 m radius and 28 cabins are estimates.

| Measurement | Earlier | Revised |
|---|---:|---:|
| Centre error in the 965 × 639 fit | 454.68 px | 1.00 px |
| Top, left and right rim errors | Outside image | 1.45, 2.12, 2.90 px |
| [2025 image](https://dutchgp.com/app/uploads/2025/10/46A9175-3.jpg) at 1,274 × 850 | 651.95 px | 9.97 px |

The second measurement transfers the projection with a similarity transform fitted to six canopy and skyline features, excluding the wheel. The median anchor residual is 3.13 pixels. The result tests visual placement across years and two lenses. It cannot recover exact depth, the wheel's surveyed axis, or the extent of seasonal changes. Haze still reduces the rim contrast too much.

The 28 cabins remain upright as the rim rotates. Each cabin has been tested in 250 orientations over 124.5 seconds. The largest attachment mismatch was 0.06 mm in the numerical geometry test. This value describes the internal joint math only. It says nothing about construction tolerances at Zandvoort.

## Trackside geometry

- Rebuilt the printed underside of the roof using six adjoining sections on the original laser-derived stations. All five joins share coordinates and UVs. The support ribs cut across the graphics. Smaller panels at the ends, handrails, stair treads and the dark chevrons in the white seating are separate details.
- The temporary stand has a darker front screen with bracing. Articulated flags, openings and wardrobe colours break up the crowd. Individual people remain low-cost rendered cards. Repetition is still visible in close views.
- Moved the start lights below the fascia. Added the reverse panel, twin lattice masts, fixtures and low boards on the outside verge. The current collision model excludes small foam signs. The larger structure, road contact and survey are unchanged.
- Reworked the shaded terrace, crew path, canopy, balcony density, poles, grass and worn strips beside the pit exit. Some upper floor openings remain too bright. Fencing close to the camera crosses part of the low foreground in the reverse view.
- The new Rust tool bakes 640 metres of previous-event wear between stations −248 and +392. It includes two rows of launches, long-wheelbase paired paths on the straight, short steering corrections and the spread of tyre tracks entering the turn. The run-time shader shades both paint and exposed aggregate, including a change in gloss. The static layer supplements the existing filtered orthophoto residual. Driver grip, temperature and wetness still come from the vehicle simulation.

![Looking along the left edge of the grid](../media/track/06/straight/gantry-06.jpg)

## How to check it

Run these commands in `apex/` with the project dependencies. The first command rebuilds the 137,208-byte lossless texture. It tests both ends and the overlap of every strip, and checks that the WebP decoder reproduces the source bytes. The geometry test checks 158 meshes including 304,552 vertices and 152,276 triangles. The independent camera check reads the terrain cache when available.

```sh
python track/launch.py
node tests/venue06.cjs
python track/perspective.py
node tests/officials.cjs
```

The timing, panel order, sector crossings, speed trap, finish and reset checks passed. The full race still needs integration with the 17-vehicle workshop catalogue. The next circuit work covers the rest of the lap, shadows at distance, banking, dune vegetation and the paddock surroundings. Keep the off-track views, as they reveal where apparently complete building faces have little depth.
