#!/bin/bash
# usage: worker3.sh GPU jobsfile outdir BIN
G=$1; F=$2; O=$3; BIN=${4:-ax}; cd /public-tools/qclock411; mkdir -p $O
while read -r name args; do
  [ -z "$name" ] && continue
  [ -f $O/$name.txt ] && grep -q "^[0-9.]* .*" $O/$name.txt && [ -f $O/$name.done ] && continue
  CUDA_VISIBLE_DEVICES=$G ./$BIN $args out=$O/$name > $O/$name.err 2>&1 && touch $O/$name.done
done < $F
echo done $F
