#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
while read -r gpu tag args;do
 if [[ $gpu = 3 ]];then host=cloudml;else host=cloudml2;fi
 COPYFILE_DISABLE=1 tar cf - k1.cu k2.cu preflight.sh lane.sh size.py protocol.md plan frozen.sha256 |mier-connect ssh "$host" -- "set -eu;test -e /dev/shm/r1138/\$(if test $gpu = 3;then echo rest;else echo axial;fi).bin;mkdir /dev/shm/r1156;cd /dev/shm/r1156;export TMPDIR=\$PWD;tar xf -;sha256sum -c frozen.sha256;python3 size.py;bash preflight.sh $gpu;/usr/local/cuda/bin/nvcc --version;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 $tag.cu -o evolve;sha256sum evolve;nohup bash lane.sh $gpu $tag $args </dev/null >$tag.log 2>&1 & echo \"$gpu $tag \$!\" >pids;cat pids"
done < plan
