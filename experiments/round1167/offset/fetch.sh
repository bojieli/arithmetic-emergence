#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for tag in rest wide;do
 v=0; if [[ $tag = wide ]];then v=.5;fi
 until test -s ../../round1150/wide/compact/$tag-centroid.npz;do sleep 30;done
 mier-connect ssh cloudml2 -- "python3 - /dev/shm/r1150/$tag.bin 5 $v" <collect.py >1150-$tag.tmp
 mv 1150-$tag.tmp 1150-$tag.npz
done
shasum -a 256 1150-*.npz >1150.sha256
