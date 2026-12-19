#!/bin/bash
# round420 5c: two lumps - head-on, orbit, relative phase; and the d=4 ambient-rho threshold test (P10).
# Pairs are run in a PERIODIC box with the background pinned.  A Dirichlet box with the monopole-tail
# ghost is wrong for a pair: the ghost coefficient is taken from the measured source, which for a linear
# superposition of two strongly nonlinear lumps is not the sum of their monopoles, and the resulting
# mismatch deposits a large spurious energy in the boundary shell (measured: +160 at d=3, J=135, L=128).
cd /public-tools/grid420
g=$1; part=$2; BIN=${BIN:-./grid}
PB(){ CUDA_VISIBLE_DEVICES=$g $BIN mode=evolve bc=box tail=1 init=radial nl=2 \
        out=10 Rc=30 nb=60 drb=1.0 cgout=200 "$@" ; }
PP(){ CUDA_VISIBLE_DEVICES=$g $BIN mode=evolve bc=per init=radial pin=1 \
        out=10 Rc=30 nb=60 drb=1.0 cgout=200 "$@" ; }
P2(){ PP nl=2 "$@" ; }
L135="tab=prof_d3_J135.txt om=0.270118604"       # d=3 J=135  E=46.255 rms=10.21 (outside the window)
L38="tab=prof_d3_J38.3958.txt om=0.394586471"    # d=3 J=38.4  E=15.702 rms=19.19
case $part in
head) for v in 0 0.02 0.05 0.10; do
        P2 d=3 n=256 h=1.0 $L135 sep=60 vb=$v phase=0       T=3000 cg=8 cgfile=cg_pair135_v$v.bin; done
      for v in 0 0.05; do
        P2 d=3 n=256 h=1.0 $L135 sep=60 vb=$v phase=3.14159265358979 T=3000 cg=8 cgfile=cg_pair135_pi_v$v.bin; done
      P2 d=3 n=256 h=1.0 $L135 sep=60 vb=0 phase=1.5707963 T=3000 cg=8 cgfile=cg_pair135_hpi.bin ;;
head2) for v in 0 0.05; do
        P2 d=3 n=256 h=1.0 $L38 sep=80 vb=$v phase=0 T=4000 cg=8 cgfile=cg_pair38_v$v.bin; done
       P2 d=3 n=256 h=1.0 $L38 sep=80 vb=0 phase=3.14159265358979 T=4000 cg=8 cgfile=cg_pair38_pi.bin
       # spacing and box convergence of the merger
       P2 d=3 n=256 h=0.5 $L135 sep=60 vb=0 phase=0 T=3000 cg=8 cgfile=cg_pair135_h05.bin
       P2 d=3 n=384 h=1.0 $L135 sep=60 vb=0 phase=0 T=3000 cg=8 cgfile=cg_pair135_L384.bin
       P2 d=3 n=128 h=1.0 $L135 sep=60 vb=0 phase=0 T=3000 cg=8 cgfile=cg_pair135_L128.bin ;;
orbit) # circular-orbit speed from round412's point-particle law: v^2 = E/(8 pi r) for equal masses
      for v in 0.14 0.17 0.192 0.22; do
        P2 d=3 n=256 h=1.0 $L135 sep=50 vb=$v orbit=1 T=5000 cg=8 cgfile=cg_orb135_v$v.bin; done ;;
d4well) # P10: ambient rho_0 imposed on the exact line of uniform vacua
      for y in 1.0 0.8 0.6 0.5; do
        PP d=4 n=${N4:-64} h=1.0 tab=prof_d4_J2200.txt om=0.358729214 ybg=$y T=${T4:-800} cg=8 cgfile=cg_d4w2200_$y.bin; done
      for y in 1.0 0.6; do
        PP d=4 n=${N4:-64} h=1.0 tab=prof_d4_J6000.txt om=0.305446997 ybg=$y T=${T4:-800} cg=8 cgfile=cg_d4w6000_$y.bin; done
      PP d=4 n=${N4:-64} h=1.0 tab=prof_d4_J3000.txt om=0.340909746 ybg=0.6 T=${T4:-800} cg=8 cgfile=cg_d4w3000_0.6.bin
      PP d=4 n=${N4:-64} h=1.0 tab=prof_d4_J3000.txt om=0.340909746 ybg=1.0 T=${T4:-800} cg=8 cgfile=cg_d4w3000_1.0.bin ;;
d3well) # d=3 control: internal structure independent of ambient rho
      for y in 1.0 0.6 0.4; do
        PP d=3 n=256 h=0.5 $L38  ybg=$y T=2000 cg=8 cgfile=cg_d3w38_$y.bin
        PP d=3 n=256 h=0.5 $L135 ybg=$y T=2000 cg=8 cgfile=cg_d3w135_$y.bin; done ;;
d4pair) P2 d=4 n=96 h=1.0 tab=prof_d4_J2200.txt om=0.358729214 sep=48 vb=0 phase=0 T=2000 cg=8 cgfile=cg_d4pair2200.bin
        P2 d=4 n=96 h=1.0 tab=prof_d4_J3000.txt om=0.340909746 sep=48 vb=0 phase=0 T=2000 cg=8 cgfile=cg_d4pair3000.bin ;;
esac
echo PAIRDONE $part
