#!/bin/bash
# round420 validation V2/V3: grid stationary lump at d=3, J=38.39578 must converge to round412's
# E=15.70234, w=0.394590, rms=19.189 as h->0 and L->infinity.
# usage: val.sh <gpu> <which>
cd /public-tools/grid420
g=$1; w=$2
run(){ CUDA_VISIBLE_DEVICES=$g ./grid mode=relax d=3 J=38.39578 tab=prof_d3_J38.4.txt every=4000 "$@" ; }
case $w in
a)  # tail=1 box scan at h=0.5  (L=40,60,80,120)
  for n in 80 120 160 240; do run n=$n h=0.5 tail=1 iters=40000; done ;;
b)  # tail=0 box scan at h=0.5  (L=40,60,90,120,160)
  for n in 80 120 180 240 320; do run n=$n h=0.5 tail=0 iters=40000; done ;;
c)  # spacing scan at L=60, tail=1 and tail=0
  for hh in 1.0 0.75 0.5 0.375 0.25; do
     n=$(python3 -c "print(int(round(60/$hh)))"); run n=$n h=$hh tail=1 iters=40000; done
  for hh in 1.0 0.5 0.25; do
     n=$(python3 -c "print(int(round(60/$hh)))"); run n=$n h=$hh tail=0 iters=40000; done ;;
d)  # V3: minimiser independence - Gaussian starts of the wrong width, and a big accurate run
  for W in 6 12 25; do CUDA_VISIBLE_DEVICES=$g ./grid mode=relax d=3 J=38.39578 n=120 h=0.5 tail=1 \
      W0=$W iters=60000 every=10000; done
  run n=320 h=0.375 tail=1 iters=60000
  run n=480 h=0.25 tail=1 iters=60000 ;;
esac
echo VALDONE $w
