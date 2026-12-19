#!/bin/bash
# round420 P10: a d=4 object entering a region of depressed ambient Y (= rho_0).
# The line of uniform Y is an exact vacuum, so rho_0 is imposed directly (ybg) in a periodic box with the
# background pinned.  Round412's scaling at d=4 gives J_min(rho_0) = 1467/rho_0.  The decisive, box-robust
# diagnostic is max|psi|^2 at late times: a surviving object rescales to rho_0^2 * 0.177, a destroyed one
# spreads over the box and max|psi|^2 falls through zero.
cd /public-tools/grid420
g=$1; part=$2
W(){ CUDA_VISIBLE_DEVICES=$g ./gridf mode=evolve bc=per init=radial pin=1 \
       out=20 Rc=50 nb=80 drb=1.0 cgout=400 d=4 n=96 h=1.0 T=2500 "$@" ; }
J2="tab=prof_d4_J2200.txt om=0.358729214"
J3="tab=prof_d4_J3000.txt om=0.340909746"
J6="tab=prof_d4_J6000.txt om=0.305446997"
case $part in
a) for y in 0.6 0.8; do W $J2 ybg=$y cg=8 cgfile=cgw_2200_$y.bin; done
   W $J2 ybg=1.0 cg=8 cgfile=cgw_2200_1.0.bin
   W $J2 ybg=0.5 cg=8 cgfile=cgw_2200_0.5.bin ;;
b) for y in 0.6 1.0; do W $J6 ybg=$y cg=8 cgfile=cgw_6000_$y.bin; done
   for y in 0.6 1.0; do W $J3 ybg=$y cg=8 cgfile=cgw_3000_$y.bin; done
   W $J6 ybg=0.3 cg=8 cgfile=cgw_6000_0.3.bin ;;
c) # d=3 control: internal structure is independent of the ambient value at d=3
   for y in 1.0 0.6 0.4; do
     CUDA_VISIBLE_DEVICES=$g ./gridf mode=evolve bc=per init=radial pin=1 out=20 Rc=50 nb=80 drb=1.0 \
       d=3 n=256 h=1.0 T=2500 tab=prof_d3_J38.3958.txt om=0.394586471 ybg=$y cg=8 cgfile=cgw_d3_38_$y.bin
     CUDA_VISIBLE_DEVICES=$g ./gridf mode=evolve bc=per init=radial pin=1 out=20 Rc=50 nb=80 drb=1.0 \
       d=3 n=256 h=1.0 T=2500 tab=prof_d3_J135.txt om=0.270118604 ybg=$y cg=8 cgfile=cgw_d3_135_$y.bin
   done ;;
esac
echo WELLDONE $part
