# Photo register

Numbers follow the order of the comparison images in the brief. Measurements in [panels.json](../lab/review13/panels.json) use the left photo in the full comparison's pixel coordinates. The right side is the previous game. The square brackets below mark descriptions of unreadable text. A visible title is a way of finding a candidate. It does not establish which file a gallery served.

| View | Visible credit or title to search for | Identity check and use |
|---|---|---|
| 01 | [197]7 Aston Martin V8 Vantage [1920x1440] | Silver, field, two auxiliary lights, woven wheels. Prefer this wheel. |
| 02 | R S Williams, 1977 Aston Martin V8 Vantage Bolt On Flip Tail | Green side, nose left, bare trees. Check rake and rocker. |
| 03 | Prestige & Performance Car, Aston Martin V8 Vantage model guide | Silver Vantage 70 plate, rear left, different wheels and tail lens finish. |
| 04 | Auto-Data, [Aston Martin V8 Vantage (2005) 4.3 i V8 32V (385 Hp)](https://www.auto-data.net/en/aston-martin-v8-vantage-2005-4.3-i-v8-32v-385hp-3054) | Catalogue link also in Sources.md. Silver, grass, five pairs of spokes, masked plate. |
| 05 | [This] supercar will be too much for most to handle | Grey head-on car in shade. Check proportions, avoid sampling colour from shadows. |
| 06 | Aston Martin AU, Vantage, V8 Twin Turbo Sportscar | Green side with lime sill, studio. |
| 07 | What Car?, Aston Martin Vantage Review 2027, Price & Specs | Green road rear, two outlets per side. Check equipment differences from 06. |
| 08 | BMW 7-series (2016) long-term test review | Black UK saloon, person at left, stone wall. |
| 09–10 | carsales.com.au, BMW 730d 2016 Review | Blue saloon, park, right-facing side and head-on. Brighter lower trim. |
| 11 | Cars & Bids, 2004 Volvo V70R VIN YV1SJ52Y842416839 | Empty plate well, P2 wagon. No visible contact patches. |
| 12 | NetCarShow, Volvo V70 (2008), pictures, information & specs | White P3, water and mountains. Reference for the general estate profile only. |
| 13 | V70V8project, Frontend transformation on my Volvo V70 P2 | Dark frontal view of a modified car. Use the P2 body and individual openings. |
| 14, 16 | Drive, Used 2016 RED Holden Commodore SS V Redline Wagon For Sale | Matching red wagon, same plate and lot. Front and rear photographed at different heights. |
| 15 | CARBIDS, 2014 Holden Commodore SS-V Redline | Right-facing side against a pale corrugated wall. Earlier VF trim. |
| 17 | 1986 PORSCHE 944 TURBO, 32,581 MILES, For Sale by Auction in Montreal | Red front, blue wall. Check daytime pod covers and bracket. |
| 18 | NetCarShow, Porsche 944 Turbo Coupe (1989), pictures, information & specs | White side, brown wall. Use stock lip and filler. |
| 19 | PistonHeads, Porsche 944 Turbo, Spotted | Red rear, grey shutter. Ignore raised wing. |
| 20 | Harry Wrzyszcz, Porsche 944 Turbo | White overhead rendering. Use as a design guide, especially panel and seals. |
| 21 | Motorcar Classics, Used 1965 Aston Martin DB5 Coupe For Sale (Special Pricing) | Silver, pale grey studio, vertical lens stacks and split small tips. |
| 22 | Nicholas Mee & Co, DB5 Door Waist Rail Finisher 1.5m | Silver, partial front in daylight. Bright ring, exposed grille, no overriders on this example. |
| 23 | Hilton & Moss, Aston Martin DB5 | Left-facing silver side, white studio, 2000 × 688 label. |
| 24 | Second crop of 19 supplied separately | 547 × 365. Same shutter, plate and wheel locations. Check local curves. Count once in overall results. |
| 25 | Owner-supplied rear three-quarter DB5, AML 1, 2048 × 1152 | Omit the strip at the owner’s request. The light on the centre bulge, roll into the deck, glass and near filler flap is clearer than in 21. This example has amber above red with both outlets on one side. Keep 21 for the game car’s lamps and pipes. |

## Evidence boundary

The comparison panels, the additional 944 rear image and the oblique DB5 photo are the direct evidence for this pass. Search and the publisher requests returned HTTP 403 at the network boundary in this workspace. No high-resolution originals were downloaded. The project contains camera measurements for other cars of the same type. Keep those as separate observations. Do not label them as the same exposures.

When full-resolution files are available, compare each to its actual left panel with [match.py](../lab/review13/match.py). Check the exposure, reflections, wheel orientation, panel gaps and trim by eye. Fit a single scale, rotation and offset using distributed features. Reject a near-duplicate from a different camera position, any substantial warp, a flipped image, or agreement confined to a plate, label or background. Extract new points only after confirming the match. Preserve the original coordinates, record the transform and image hash, and refit the entire baseline if the observations change. No publisher pixels are distributed with the game.
