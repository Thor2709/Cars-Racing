# Porsche comparison and engineering notes

31 December 2026 · Research for 06 on the shipped 04 and 05 shapes

**What changes next**. Rebuild the 944 lower nose, the base of the pop-up bucket, the sloping rear glass frame and the upper door cut. Preserve a copy of the earlier pane outlines. On the 930, separate roof and pillar curvature from the exaggerated body ridge over each lamp. Locate the quarter vent in the flared panel before cutting its throat. The working play build remains 05.

[944 visual proof](../media/updates/2026-12-31-1646-08.jpg) · [930 visual proof](../media/updates/2026-12-31-1646-09.jpg) · [Photograph index](ReferenceLibrary.json) · [Repeated views](PorscheRepeats.json) · [Lens measurements](PorscheLamps.json)

## Photographs

The current selection adds **318** decoded images from six galleries, including **213** with both dimensions at least 3,840 × 2,160. Pixel dimensions include the background. The 944 Turbo S images from this shoot are 2,000 pixels wide. The higher-resolution M030 supplements them. It is a different car. The four 930 cars do not prove the exact four-speed, uprated engine and body combination. The privately shared comparisons show the requested source photos between renders. The public files carry the two models, the measured traces and attribution. Copyright in the original photography stays with its creators.

| Collecting Cars lot and image prefix | Kept | Primary use | Limits |
| --- | ---: | --- | --- |
| [1988 944 Turbo S](https://collectingcars.com/for-sale/1988-porsche-944-turbo-s) · p44rose | 70 | Both profiles, lamp cycle, hatch, bay | US trim, prior track use, returned to road configuration |
| [1989 Turbo M030](https://collectingcars.com/for-sale/1989-porsche-944-turbo) · m30new | 52 | Closed side windows, panel details, jack, lamp, underside | UK equipment. Exclude damage and option label artwork |
| [1989 Turbo LE](https://collectingcars.com/for-sale/1989-porsche-911-930-turbo-le) · le89 | 82 | Upper shell, red paint response, louvres, paired outlets, engine lid and fan | UK Limited Edition, Getrag G50. Confirm uprated components individually |
| [1989 G50 Turbo](https://collectingcars.com/for-sale/1989-porsche-911-930-turbo) · pr89r | 85 | Independent upright lamp, hatch grille, wheel arches, glass and trim | Ordinary G50. Keep standard stone guards out of the slotted trim study |
| [1988 Turbo](https://collectingcars.com/for-sale/1988-porsche-911-930-turbo) · pr88r | 14 | Side, end views, rim, bellows and instruments | White car. No lens metadata on the profile |
| [1987 Turbo](https://collectingcars.com/for-sale/1987-porsche-911-930-turbo) · pr87l | 15 | Left-hand-drive interior, stone guard, tail lamp | Different year and running gear |

The [catalogue notes](../refs/porsche_views.py) are a first visual sort. Treat identified detail as a lead until the factory drawing, year and second view agree. The search source lists are [74](../refs/motor74), [76](../refs/motor76) and [78](../refs/motor78). The initial 319 links contained one invalid image. It was removed. Gallery IDs are search labels, not part designations.

**Repeated angles.** Screening 562 photos by subject covered 83,036 pairs. Nine likely repeats and 45 similar projections deserve human review. Count 039 and 040 in p44rose as one head-on pose even if illumination differs. The jack in m30new 057 and the label area in 067 share background and parts of the jack. That pair shows why matching a background does not justify removing a photo. None of the 14 measured controls are flagged as likely copies of one another. Same-day angles and different trims are not independent samples of the factory shape.

## Measurement design

The seven cameras for each car have two wheel centre anchors and a hand-picked perimeter in an uncropped, 800-pixel-wide frame. Original EXIF focal length and sensor width constrain perspective. Treat the export as full-width except where the original pixel size supports an explicit crop hypothesis. The Sony images include resizes and the Nikon gallery is cropped. Lens distortion, camera pitch, wheel offset and crop cannot be recovered uniquely here.

- The earlier free fit pushed the 930 profile to a four-metre lower bound. The Nikon D850 and 40 mm lens, scaling 8,256 sensor pixels to an 8,195-pixel crop, give about 7.7 m with the pose refit. Both solutions stay in the camera records. The optical distance is a model parameter.
- The [solver](../road/newview.py) shares the lens equally across both outer body envelopes. The principal point stays at the image centre. Aiming changes the rays before division by depth. The CPU projector, GL renderer and inset cameras use the same projection. The frozen camera and physical wheel dimensions participate in the result. Outer-body scores are in-sample.
- Side glass, windscreen and headlamp marks do not steer the camera. The photographed opening around a lowered window still counts. The material mask contains whole projected panes. Occlusion by pillars, mirror or trim can bias the result. The [glass test](../road/glass_study.py) separates a trial pose, two scale factors and a slope from any edit to the actual model.
- Each window fit uses a profile and front and rear three-quarter views of one car. Four further photographs test it, two of them from another car. Values below are mean intersection over union. The held status applies to the pane fit. All cameras still used the body outline.

| Car and group | Body 04 | Body 05 | Glass 04 | Glass 05 | Trial glass |
| --- | ---: | ---: | ---: | ---: | ---: |
| 944 · all seven | 93.3% | 92.8% | 72.2% | 66.0% | 73.9% |
| 944 · four held | 93.0% | 92.8% | 75.9% | 68.1% | 76.7% |
| 930 · all seven | 92.6% | 92.8% | 71.7% | 67.3% | 75.1% |
| 930 · four held | 92.4% | 92.6% | 73.3% | 66.7% | 74.6% |

### 944 Turbo S

The [isolated trial](Glass06-8.json) suggests moving the pane forward about 36 mm and down 34 mm in the working model. Its height shrinks by 7.7%. Both independent M030 projections improved. The closed US front gained only 0.075 percentage points. In the raised-lamp training view overlap fell from 63.9% to 58.8%. Keep the trial as a direction for a new roof seal, pillar and door surround. Do not apply a global translation or use this as a millimetre measurement of a Porsche.

The 05 auxiliary lamp rectangles sit proud of the bumper. The reference shows a softer radius around a longer horizontal opening and a recessed centre strip. The pop-up cut needs a tapered return and the locally visible seal. The nose should taper to the light panel with smaller steps above the lower intake. The rear light cluster shows thick borders and a flat outer wrap. Keep the wide US rear pads and side markers out of the UK comparison. Check the door body line and hatch side trim at normal racing distance as well as close up.

### 930 Turbo S

The [isolated trial](Glass06-9.json) reduces pane length by 11.1% and shifts its centre rearward about 28 mm. It improves both held front views but fails to beat 04 on either held side. Keep the older rear quarter and gutter curve for reference. The B pillar and door frame angles still need to be solved independently. The 05 wing shelf is tall, the deck lid has excess crown above the reflector, the corner lamps are too boxy and the rear tips protrude. The LE close-up shows thin, suspended dark vanes. The current intake has a tall humped surround, a heavy edge and broad shiny shelves. Check the target option and the local flare before remeshing it.

### Lamp observations

The [clear-cover test](../road/porsche_lamps.py) excludes the bezel and secondary units. The two UK LE photos put the near 05 lens centre 3.8 and 4.9 pixels high. The opposite lens is 5.1 and 2.4 px low. Rerunning at 95% and 105% of the assumed focal length preserves these directions. The opposite signs argue for checking lamp spacing, camera roll and fender shape together. The standard Turbo places the near centre about 8 px low and 10 px right, with a rear hub residual over 14 px. It is a poor control for a single-axis correction. The raised 944 lens looks roughly 6 px high and 4 px left. The far cover almost coincides. Glare and the tilt of the projecting lens make the cutline difficult to pick. Never use the lit halo to set physical lens size.

## Factory parts and engine timing

[Porsche Classic parts catalogues](https://www.porsche.com/uk/accessoriesandservice/classic/genuineparts/originalpartscatalogue/) were checked alongside the photographs. The following are one-based PDF pages. The parts tables after each drawing distinguish model, option, left and right handedness. An exploded diagram can locate an attachment and its neighbours. It cannot supply vertex coordinates or a measured joint travel.

| Catalogue | Page and illustration | Use |
| --- | --- | --- |
| [911 1987–89](https://files.porsche.com/f/332100/d9aa767183/kat012-e-911-89-katalog.pdf) | 118 · 107-45, 167 · 202-16 | Charge-air cooler, turbo and related plumbing |
| Same | 357 · 803-05, 360 · 803-10, 670 · 905-00 | Rear lid hinges and latch, spoiler, front lamp |
| [944 1985–88](https://files.porsche.com/f/332100/bd73fc6b83/kat008-e-944-88-katalog.pdf) | 359 · 802-15, 362 · 802-20, 364 · 803-00, 367 · 803-05 | Front bumper, sill cover, bonnet, glass hatch and spoiler |
| Same | 531 · 905-00, 538 · 905-11 | Main lamp and drive motor versus Turbo additional lamps |
| [944 1989–91](https://files.porsche.com/f/332100/4b77650738/kat014-e-944-91-katalog.pdf) | Adjacent model years | Cross-check revised hardware before using M030 photographs |

Use the engine system specifications and firing-order pages in [service references 77](../refs/motor77). Keys ending 1481 and 1508 cover the 944. Keys ending 1031 and 1047 cover the 930. Dry engine weights are separate from kerb mass and axle distribution.

| Engine | Bore × stroke | Compression | Order | Engine events at 6,000 rpm |
| --- | --- | --- | --- | ---: |
| 944 M44.52 | 100 × 78.9 mm | 8.0 to 1 | 1–3–4–2 | 200/s |
| 930/66 baseline | 97 × 74.4 mm | 7.0 to 1 | 1–6–2–4–3–5 | 300/s |

The M44.52 table lists 184 kW, 250 PS or 247 SAE hp at 6,000 rpm and 350 Nm at 4,000 rpm. Idle is 840 ± 40 rpm, cut 6,500 ± 20 rpm, dry weight 193 kg. The 930/66 and US 930/68 tables show 221 kW and 430 Nm versus 210 kW and 390 Nm, with dry weights of 269 and 279 kg. The game targets a separate 330 PS upgrade. Preserve its provisional curve until an upgrade-specific primary sheet, gearbox and mass measurements are available. The current front static fractions are estimates.

The [Rust timing bench](../road/crank.rs) identifies the opposing banks as 1–3 and 4–6. The LS3 uses odd and even cylinders. A cylinder-head group does not specify the final path through a crossover or turbo. Seven tests cover bore, stroke, chamber ratios, paired travel, cylinder and bank order, start, stop and RPM ramps through 96 kHz. Combustion pressure, valve lift, turbine flow, silencers and matched microphone measurements remain open.

## Reproduction

Run from the apex directory. Interpret raw 04 and 05 bodies as full studio GLBs. Rendering and refitting require local originals, the compiled scan helper and the Python dependencies used by road/newview.py. The tests below need only Python with NumPy and a Rust compiler.

```sh
python tests/porsche.py
rustc --test -O road/crank.rs -o /tmp/apex-crank
/tmp/apex-crank
```

The original seven-parameter diagnostics are pga and pgb. The measured camera files run from pgc to pgi, with matching -lenses.json files. Reproject from the road directory with newview.py, then run glass_study.py for IDs 8 and 9, porsche_lamps.py for the lamp sweep and porsche_detail.py for fresh close-ups. No source photographs are embedded in the game or required for the numeric regression tests.
