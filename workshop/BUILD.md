# Model workshop

This folder goes beside grid8 and revised. The grid8/models folder holds the original user-supplied GLBs, including the incomplete final image in DJ. The revised project holds the driveable copies. The workshop contains generated silhouette masks, fitted parameters and source. The reference pictures are not embedded in the models.

Use Python 3 with Pillow, numpy and scipy, Node 20 or later, a C++ compiler, DejaVu Sans fonts and the packages listed in revised/package.json. To rebuild the workshop in Linux, run these commands at the project root after extracting the source archive.

    cd revised
    npm ci
    cd ../workshop
    ln -s ../revised/node_modules node_modules
    mkdir -p cache models views
    g++ -std=c++17 -O3 -shared -fPIC src/trace.cpp -o fit/lib.so
    node src/extract.mjs
    export OPENBLAS_NUM_THREADS=1
    python3 src/bake.py 4096
    python3 src/bake.py 1024
    python3 src/export.py 4096
    python3 src/export.py 1024
    python3 src/report.py
    cd ../revised
    ln -s ../workshop/models Masters
    sh build.sh

The supplied fit/0.json through 7.json are sufficient for export. Optional refitting with python3 src/fit.py requires the masks at fit/art0.png through fit/art7.png. The included masks contain only the thresholded outline, extracted from the reference artwork. The fit optimizer can vary slightly across platforms. The bake step reuses texture files in cache. Use a fresh cache directory to change their generation.

For headless renders, install Chromium at /usr/bin/chromium or change the executable path in src/studio.cjs. In workshop run the commands below. The b set comes from the prior game import, and the a set reads the master GLBs. Rendering all 112 frames at full quality is slow on software WebGL.

    node src/studio.cjs 1920 ba 01234567 hero 0 90 -90 89 150 180
    python3 src/package_views.py

The original Drive assets are unchanged. The three.js alignment, scale conventions and material overrides used for the baseline are in src/photo.js. The source GLBs include their original metadata. Reference silhouettes were measured from the CG character images in the World of Cars gallery, in order of vehicle ID at https://bdd.worldofcars-forum.fr/images/personnageshd/ with the filenames boost.png, dj.png, wingo.png, snot_rod.png, mcquee12.png, sally.png, dochud12.png and the_king.png. These images are visual references, and the production meshes and native texture files are unavailable.
