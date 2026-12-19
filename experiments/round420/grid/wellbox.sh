#!/bin/bash
# round420 P10 box convergence.  A sub-threshold d=4 object in a depressed ambient Y disperses, but in a
# closed periodic box the dispersed charge must re-collapse eventually, so "destroyed" has to be separated
# from "box too small".  Pure box scan at fixed spacing h=1.5, in d=4.
cd /public-tools/grid420
g=$1
W(){ CUDA_VISIBLE_DEVICES=$g ./gridf mode=evolve bc=per init=radial pin=1 \
       out=20 Rc=50 nb=80 drb=1.5 cgout=400 d=4 h=1.5 "$@" ; }
J2="tab=prof_d4_J2200.txt om=0.358729214"
J6="tab=prof_d4_J6000.txt om=0.305446997"
for n in 64 96 112; do W n=$n $J2 ybg=0.6 T=2000 cg=8 cgfile=cgwb_2200_06_n$n.bin; done
for n in 64 112      ; do W n=$n $J6 ybg=0.6 T=2000 cg=8 cgfile=cgwb_6000_06_n$n.bin; done
for n in 64 112      ; do W n=$n $J2 ybg=1.0 T=2000 cg=8 cgfile=cgwb_2200_10_n$n.bin; done
echo WELLBOXDONE
