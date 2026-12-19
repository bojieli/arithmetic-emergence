#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
run=$1;k=$2
if [[ $k = 1 ]];then host=cloudml2;tag=axial;name=light;else host=cloudml2;tag=heavy;name=heavy;fi
until test -s "../../round$run/$name/compact/$tag-modes.npz";do sleep 30;done
mier-connect ssh "$host" -- "cd /dev/shm/r$run;python3 - $tag $k" <collect.py >"$run-$k.tmp"
mv "$run-$k.tmp" "$run-$k.npz"
