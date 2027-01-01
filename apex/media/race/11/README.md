# Five 11 A driving captures

1 January 2027. These frames are direct Chromium screenshots of the hosted build rendering WebGL 2. The selected car starts on fresh, cold tyres. They are examples of the instrument display, separate from the timed three-lap tests. After loading the game the capture browser was disconnected. The physics loop advanced a fixed number of 120 Hz steps before rendering. No filters or overlays were applied afterwards.

- q20c-15-2-1640 shows the Volvo V70 R, wet at sunset.
- q20c-16-0-2030 shows the Holden SS V Redline, dry daylight.
- q20c-9-0-1750 shows the 930, dry at dawn.
- q20c-4-0-2010 shows McQueen, dry daylight.
- q20c-1-0-2300 shows DJ, dry at sunset.

The JSON companion records the forces, temperature, wind, energy, rendered triangles and dashboard checks. These screens were captured before the 12 A driving policy update. The same screens are available using Y. Use tests/drive11.cjs with the version 11 A Hosted directory and the RUNS array below to repeat.

    RUNS='[[15,2,1,[1640]],[16,0,0,[2030]],[9,0,3,[1750]],[4,0,0,[2010]],[1,0,1,[2300]]]' node tests/drive11.cjs Hosted samples q20c
