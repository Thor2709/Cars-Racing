# Passing and braking at Zandvoort

The revised drivers completed 16 standing-start races without triggering a single car or rail contact. They still made **254 passes**. The old version finished all the same races, but the cars often ran into the back of the next car in line. Look at the distance between McQueen and Doc in the Turn 1 comparison.

The test uses the eight revised film cars and the other seven entries from checkpoint 05. The same cars, tyres, physics, starting order, track, speed settings and contact code run on both sides. Only the traffic decisions changed. The hosted game stays on its last verified checkpoint while the new version is in review.

[Measurements for each race and stopped car](Traffic06.json) · [Earlier contact audit](FilmContacts06.json) · [Camera pairs](../media/race/06/README.md)

## Matching the original 16 races

Each of the eight film cars starts at the back once on the film grid and once on a mixed grid. All eight slots are driven automatically at Pro pace. Timings start at the green light, so they include the standing start.

| Measurement | Earlier decisions | Revised decisions |
|---|---:|---:|
| Finishers | 128 of 128 | 128 of 128 |
| Separate starts of contact | 8,536 | 0 |
| Pairs requiring a contact correction, summed over ticks | 33,067 | 0 |
| Speed exchanges in the contact solver | 30,842 | 0 |
| Body rectangle overlaps, summed over pairs and ticks | 56,676 | 0 |
| Closest signed clearance | −0.863 m | +0.512 m |
| Smallest margin to a road edge | +0.439 m | +0.500 m |
| Completed passes | 327 | 254 |
| Changes of order retained at the finish | 261 | 201 |
| Mean finishing time | 141.358 s | 143.233 s |

A car takes an average of **1.875 seconds longer** to finish. The revised field completed 73 fewer passes. The older total includes changes of order in races with contact. The old results do not tell us which passes would have succeeded without that contact.

## What changed

Drivers now estimate how quickly each relevant gap is closing. A nearby car on the opposite side no longer hides a slower car in the same lane. A driver checks for another car arriving from behind before committing to a pass. Both cars hold their chosen sides for a short interval. The steering request blends back toward the normal line once the nearby cars have cleared.

The following distance uses half the two actual body lengths, a fixed reserve of 1.2 metres and 0.078 seconds of speed. The closing-speed calculation allows 6.75 m/s² of deceleration. It adjusts the leader's speed for the different paths around a bend. The planner accounts for the measured car widths, lateral velocity and predicted movement over the next 0.42 seconds. Those reserves are driving policy choices. They need further tuning against real drivers.

A stopped player raises a different problem. Approaching drivers form one queue and choose the side with more room. They use the length and width projected across the road at the player's actual heading. If the road is too narrow, a driver waits. The game never moves the obstacle to make room. The original contact resolver remains active.

With AUTO off the human car receives no steering, throttle or braking command from this planner. Air resistance can still change in another car's wake. The manual curved-road test recorded zero rack demand at neutral steering on all 15 cars. The 22 Rust unit tests include new checks for sideslip, following distance and the speed allowed when approaching a stopped car.

## Four laps at each available difficulty

Each row covers all 15 player choices on both grids. Thirty races with eight entries each give 240 finishers and 960 individual laps per setting.

| Pace | Passes | Closest car gap | Smallest track margin | Contacts |
|---|---:|---:|---:|---:|
| Rookie | 976 | 0.446 m | 0.395 m | 0 |
| Club | 862 | 0.501 m | 0.396 m | 0 |
| Pro | 692 | 0.374 m | 0.485 m | 0 |
| Expert | 642 | 0.429 m | 0.476 m | 0 |

All **960 entries completed 3,840 laps**, with 3,172 passes. Independent body checks evaluated 16,024,657 nearby pairs. No body rectangles overlapped, no measured road edge was crossed, and the rail solver made no corrections. The selected entry uses its own pace even in AUTO. The four settings adjust its opponents.

## One full-distance run

The [72-lap mixed-grid replay](Traffic06.json) starts Sally at the back with Expert opponents. All eight cars finished their full distance for **576 individual laps** in this additional test. Minimum separation by the body test was 0.974 m and the smallest estimated edge clearance was 0.722 m. There were 19 changes of running order, excluding moves past lapped traffic. The simulator recorded no contact corrections, overlaps or excursions. This checks a long run of the simulation by itself. A browser performance test over the same duration remains separate.

## A stopped or spun player

A manual car starts under braking with no steering or throttle. The seven other cars approach from a shifted grid. A car counts as past only after reaching a station 12 metres beyond the obstacle. For a driver to count as waiting after 32 seconds it must be behind the stopped car by at least four metres and below 0.35 m/s.

| Test | Cases | Past | Waiting | Closest car gap | Smallest track margin |
|---|---:|---:|---:|---:|---:|
| Facing forward, 20 stations | 1,400 | 9,800 | 0 | 0.317 m | 0.211 m |
| At 45°, 90° or 140°, five stations | 180 | 1,110 | 150 | 0.353 m | 0.137 m |

No player impacts, opponent contacts, barrier projections, road-edge crossings or rectangle overlaps were observed in either final set. The 150 waiting cars were in 30 cases at the narrow section around station 1,480 m. In 16 cases all seven waited. A driver who has spun can press **F** to recover at the same station.

For a smaller, identical 140-case reference set the old planner required 24,980 solver steps involving the player. The revised planner brought this to zero. Earlier test versions exposed a stalled queue, an approach too close to the shoulder, and a 13 mm overlap between two cars going around a sideways vehicle. Shortening the move toward the shoulder and adding a 0.95 m reserve in this queue addressed those cases.

## How to interpret the checks

- The simulator runs at 120 Hz. A continuous sequence of contacts for one pair counts as one start. If they separate for a tick and touch again, the next contact counts as a new start. This measure can be much higher than the number of crashes a spectator would perceive.
- The separate footprint test reconstructs positions from the road frame, body angle and full unpadded model dimensions. It examines pairs within 16 metres of longitudinal separation, or 12 metres for the stopped tests. It projects both rectangles on their four axes. A negative result means overlap. A positive result describes a separating axis. The test is two-dimensional, so it cannot certify clearance between individual pieces of bodywork in three dimensions.
- The edge test uses the half-width of the local road sample and the body width projected at the current heading. It is an estimate of vehicle clearance using the measured track, with no extra allowance for a paved runoff.
- A pass counts when a pair reverses order and the car in front clears the other by half their combined lengths plus 0.45 m. The final ranking uses finishing times. A pass and repass count twice during the race.
- These are repeatable scenarios. They do not cover every steering input, late cut across the field, loss of control, high-speed impact, controller or combination of real driving conditions. Driving by hand and the quality of the camera still need separate assessment.

## Reproducing the tests

Use the version of this directory that accompanies the measurements, including the full Git history for the comparison. Install Rust with the wasm32-unknown-unknown target, Node.js and the project dependencies. From the apex directory run the following commands. The observation probes run only in a temporary build.

```sh
mkdir -p dev/traffic
old=8819b089ba9d7fd1d0a32cac5cfb174466a8a93a
python tests/traffic.py dev/traffic/base2.json --previous "$old" --record 10
python tests/traffic.py dev/traffic/final.json --record 10
for level in 0.79 0.92 1 1.025
do
 python tests/traffic.py dev/traffic/wide-$level.json --ids 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14 --laps 4 --level "$level"
done
python tests/traffic.py dev/traffic/long.json --level 1.025 --ids 5 --modes 1 --laps 72
stations=120,370,660,1480,3060
python tests/traffic.py dev/traffic/park0r.json --park "$stations" --ids 2,10 --previous "$old"
python tests/traffic.py dev/traffic/park6.json --park "$stations" --ids 2,10
python tests/traffic.py dev/traffic/park6all.json --park 120,180,370,660,1480,3060,402,505,735,1115,1380,1450,1770,2010,2580,2900,3170,3350,3710,3970 --ids 0,2,7,10,14
python tests/traffic.py dev/traffic/spin6.json --park "$stations" --ids 2,10 --angles 45,90,140 --locations 0,.75,-.75
python tests/traffic_check.py
python tests/traffic_stage.py
WASM="$PWD/dev/traffic/after/engine.wasm" node tests/manual.cjs
node tools/traffic-chart.cjs dev/traffic/base2.json dev/traffic/final.json
node tests/replay-grid.cjs
python tools/traffic_gallery.py
```

The graphics steps use Sharp and Playwright with Chromium. The figures retain full body bounds, the original cars and matched in-game cameras. The projections use the saved poses rounded to one millimetre and 0.001 radians. The numerical tests use the unrounded state every tick.
