# Grid 08 | Revised models

## Files and use

The eight GLBs in Masters are self-contained. Each has a Shell node and four independently centered wheel hubs named FL, FR, RL and RR. The nodes use metres, Y up and the nose towards negative Z. Rotate each wheel around its local X axis. The supplied program steers the front hubs about Y. The source poses have been baked to static geometry. The cars do not have facial animation rigs.

A viewer that supports glTF 2.0 and KHR_materials_clearcoat will show the additional lacquer layer. The base metallic and roughness properties also work in a standard glTF renderer. Use an environment light for reflections. The studio comparisons use Three.js with a RoomEnvironment, a soft floor shadow, directional lights and ACES tone mapping.

## Driving

Put play.html beside the extracted Masters folder. Open play.html in a desktop WebGL 2 browser. Press Load 4K and choose all eight GLBs in Masters. This gives the page read access to those files until you close it. Wait for 4K on. Selecting another driver switches to that car's master. Press 4K on to switch back to compact models. If you serve the same folder from localhost, the program requests the selected GLB automatically. The seven opponents use 1K maps to limit memory use. The player model can use several hundred MB of graphics memory with mipmaps.

Use More cars to show the second page. Press Enter to race or Space to spectate. Use W and S for throttle and brake, A and D for steering, C for the camera, M for sound and Esc to pause. R restarts a race. Engine and chassis parameters are estimates.

## Interpreting the changes

Each before view is the uploaded model aligned and shaded as in the first game import. DJ's source file ends within its last embedded windshield image. The original loader shows a blank windshield. The revision uses newly generated eye artwork. Sally's original mesh has front wheels turned, which changes the projected width. The revision straightens the axes.

For each car a projected triangle silhouette was compared with the alpha contour from one collected CG promotional view. The fit adjusts the camera, width, stance, roof and wheel scale, with separate local changes at the nose, wing or rear quarter where applicable. The camera was fitted to the revision and then held fixed to project the original for the outline plot. The overlap number is intersection divided by union in that projection. It is sensitive to pose, focal length and masking. It measures neither three-dimensional accuracy nor correspondence with an unseen production mesh. The seven comparison renders use their own consistent studio cameras.

The lengths used to scale the inputs were assumed, from 4.05 to 5 metres. Dimensions in dimensions.csv are axis-aligned bounds including all visible parts, wings, spoilers and wheels. Unseen surfaces still depend on the uploaded geometry. There are no certified production dimensions.

The revision uses surface subdivision with shared edge displacements, cabin and body reshaping, wheel shoulders and trim, revised eyes and shaped mouth surfaces. Doc uses his original grille with new split brow geometry. The supplied UV layouts, parts of the paint, logos and small markings are retained. The maps have a 4096 px long edge with their aspect ratio preserved. Material masks, iris detail, parts of the lettering, carbon weave and finish variation were generated at output resolution. Retained artwork is resampled and cannot recover fine lettering absent in its source. See maps.csv for every embedded image size.

## Credits

See Model credits.json and the asset metadata in each GLB for author, source and CC BY 4.0 attribution. Modifications are described above. The characters, brands and likenesses remain subject to third-party rights. The mesh licences do not confer Disney or Pixar rights for public distribution. Keep the attribution with the models. Treat this as a private working study.
