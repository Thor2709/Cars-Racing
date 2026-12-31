# Road lamp tests · development 05

[See the overview with the same angles on all seven cars](../../../updates/2026-12-31-1316.jpg)  
[Inspect the game settings on desktop and mobile](settings/)  
[Inspect the green Vantage on the circuit in four lighting conditions](circuit/)

| Vehicle | Rear light design in this revision | Front light control |
| --- | --- | --- |
| [944 Turbo S](8/) | Split the lower brake and position cells. The clear chamber lights in reverse. | The main lamps lift before lighting. A new opening in each pop-up face clears the bowl. Two auxiliary pairs cover high beam and fog. |
| [Porsche 911 Turbo S, type 930](9/) | The two outer red lamps carry stop and tail functions. The centre script panel and small bumper reflectors stay passive. | Twin-filament beams and separate fog lamps |
| [DB5](10/) | The middle red lens has two intensities. The lower white lens lights in reverse. | Warm beams and position lamps |
| [1977 V8 Vantage](11/) | Separate clear, amber, brake and tail lenses | The inner spot lamps operate with high beam. Low beam can be supplemented with fog lamps. |
| [2005 V8 Vantage](12/) | The top brake cells, lower rail, reversing bank and high centre stop light switch independently. | Dipped projector and separate high beam |
| [Current Vantage](13/) | A thin running light with separate stop and reverse rows | White running lights and a multi-cell headlamp |
| [730d xDrive M Sport](14/) | Split the L-shaped guides, 18 brake cells per side, clear reverse strip and bumper reflectors. | Cropped rings, projectors and optional fog lamps |

## How to read the evidence

The vehicle folders contain **39 studio comparison pairs**. Each pair uses a locked view and exposure. The neutral studio makes the active glass and the parts behind it visible. The new illumination values come directly from the game rig. The old values use the previous shared headlamp and tail-light equations. These renders leave the 944 lamps raised. Each circuit folder image is an actual WebGL capture of the game on the Fast preset. Weather, viewing direction, camera distance and control state stay fixed between those frames. These comparisons use the standard development mesh, including two-ray ambient occlusion for iteration.

The [electrical record](states.json) gives the exact positions of both studio cameras and the source mesh hashes. The lamp and control checks use the real material assignments. For each car they exercise all 192 combinations of four times, four switch states, three braking pressures, two gears and the two fog positions. An additional four inspector states bring this to 196 checks per car. The 944 also completes 90 frames of closing and opening with a bulb interlock. These tests check switching. They cannot tell whether a metal plate hides a light. The close-ups caught that problem on the 944, prompting a second geometry revision.

To reproduce the check from the apex directory, run `node tests/lamps.cjs models /tmp/states.json` after building matching 05 models. The archived 04 GLBs lack the new circuits. For comparisons, use `road/lampstudy.py` with a frozen copy of each input mesh. Use `node tests/panel.cjs` for the current settings screen or supply an earlier build directory to add the baseline.

## Interpretation

Lamp geometry follows photographs of road cars with different market equipment. Intensity, scatter, lens transmissivity and colour temperatures are visual approximations. Exact switching for every production option, headlight photometry and regulatory beam compliance remain unverified. Chrome, lens brightness and paint should be reviewed on hardware in both graphics modes. The comparison includes no track geometry changes.
