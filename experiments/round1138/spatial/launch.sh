#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for host in cloudml2 cloudml;do
 if test "$host" = cloudml;then dir=/dev/shm/r1138;gpu=3;else dir=/dev/shm/r1138;gpu=4;fi
 COPYFILE_DISABLE=1 tar cf - protocol.md overtone.cu lane.sh plan preflight.sh frozen.sha256 | mier-connect ssh "$host" -- "set -eu;mkdir $dir;cd $dir;export TMPDIR=$dir;tar xf -;sha256sum -c frozen.sha256;bash preflight.sh $gpu;df -h .;nvidia-smi -i $gpu --query-gpu=index,memory.free,utilization.gpu --format=csv;/usr/local/cuda/bin/nvcc --version;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 overtone.cu -o overtone;sha256sum overtone;while read gpu tag args;do if [ \"\$gpu\" = $gpu ]; then nohup bash lane.sh \"\$gpu\" \"\$tag\" \$args </dev/null >\"\$tag.log\" 2>&1 & echo \"\$gpu \$tag \$!\" >>pids;fi;done <plan;cat pids"
done
