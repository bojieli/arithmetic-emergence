#!/bin/bash
cd /public-tools/grid420
g=$1; w=$2
E(){ CUDA_VISIBLE_DEVICES=$g ./grid mode=evolve bc=per init=noise out=20 Rc=30 nb=60 drb=1.0 pin=1 "$@" ; }
case $w in
f3) E d=3 n=256 h=0.5 rho=1e-2 smooth=320 seed=1 T=4000 cg=8 cgfile=cgf_d3_1e-2.bin
    E d=3 n=256 h=0.5 rho=5e-2 smooth=320 seed=1 T=4000 cg=8 cgfile=cgf_d3_5e-2.bin
    E d=3 n=256 h=0.5 rho=1e-2 smooth=320 seed=1 T=4000 noatt=1 cg=8 cgfile=cgf_d3_1e-2_noatt.bin
    E d=3 n=256 h=0.5 rho=1e-3 smooth=320 seed=1 T=6000 cg=8 cgfile=cgf_d3_1e-3.bin ;;
f4) E d=4 n=96 h=1.0 rho=1e-2 smooth=160 seed=1 T=4000 cg=8 cgfile=cgf_d4_1e-2.bin
    E d=4 n=96 h=1.0 rho=1e-3 smooth=160 seed=1 T=4000 cg=8 cgfile=cgf_d4_1e-3.bin
    E d=4 n=96 h=1.0 rho=1e-4 smooth=160 seed=1 T=4000 cg=8 cgfile=cgf_d4_1e-4.bin
    E d=4 n=96 h=1.0 rho=1e-2 smooth=160 seed=1 T=4000 noatt=1 cg=8 cgfile=cgf_d4_1e-2_noatt.bin ;;
f2) E d=2 n=1024 h=0.5 rho=1e-2 smooth=320 seed=1 T=8000 cg=8 cgfile=cgf_d2_1e-2.bin
    E d=2 n=1024 h=0.5 rho=1e-3 smooth=320 seed=1 T=8000 cg=8 cgfile=cgf_d2_1e-3.bin
    E d=2 n=1024 h=0.5 rho=1e-2 smooth=320 seed=1 T=8000 noatt=1 cg=8 cgfile=cgf_d2_1e-2_noatt.bin ;;
esac
echo FASTDONE $w
