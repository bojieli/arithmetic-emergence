#!/bin/bash
set -euo pipefail
date
while ! test -f ../r1139/compact/axial5.npz;do sleep 10;done
for trial in {1..30};do
 if bash preflight.sh 0; then
  read -r gpu tag args < rest.plan
  exec bash lane.sh "$gpu" "$tag" $args
 fi
 sleep 10
done
exit 1
