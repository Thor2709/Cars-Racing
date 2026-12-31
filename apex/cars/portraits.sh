#!/bin/sh
# Run in cars, using a Python virtual environment with bpy 4.5.4 and numpy.
set -eu
unset PYTHONPATH
export CPU="${CPU:-2}" PX="${PX:-3840}" N="${N:-14}" MINSPP="${MINSPP:-4}" ADAPT="${ADAPT:-.042}"
export TAG="${TAG:--portrait}" SKIP=1 HI=1
for i in "$@"; do
  echo "Car $i" "$(date -u)"
  nice -n 6 "$BLENDER_PYTHON" src/expose.py -- "$i" film art
done
