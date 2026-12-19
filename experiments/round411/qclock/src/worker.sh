#!/bin/bash
# usage: worker.sh GPU jobsfile [outdir]   (jobs: "name args...")
G=$1; F=$2; O=${3:-kick}; cd /public-tools/qclock411; mkdir -p $O
while read -r name args; do
  [ -z "$name" ] && continue
  [ -f $O/$name.end.snap ] && continue
  CUDA_VISIBLE_DEVICES=$G ./ax $args out=$O/$name > $O/$name.err 2>&1
done < $F
echo done $F
