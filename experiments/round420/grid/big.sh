#!/bin/bash
# round420: large-box formation runs (float32) where the Jeans length is well inside the box,
# plus the d=4 and d=2 grid-relax validation at the spacings those runs use.
cd /public-tools/grid420
g=$1; w=$2
F(){ CUDA_VISIBLE_DEVICES=$g ./gridf mode=evolve bc=per init=noise pin=1 out=25 Rc=40 nb=80 drb=1.0 "$@" ; }
R(){ CUDA_VISIBLE_DEVICES=$g ./grid mode=relax bc=oct tail=1 every=5000 "$@" ; }
case $w in
val4) for hh in 2.0 1.5 1.0 0.75 0.5; do n=$(python3 -c "print(int(round(60/$hh)))")
        R d=4 n=$n h=$hh J=2200 tab=prof_d4_J2200.txt iters=40000; done
      for hh in 1.5 1.0; do n=$(python3 -c "print(int(round(90/$hh)))")
        R d=4 n=$n h=$hh J=2200 tab=prof_d4_J2200.txt iters=40000; done
      for hh in 1.0 0.5; do n=$(python3 -c "print(int(round(60/$hh)))")
        R d=2 n=$n h=$hh J=5 tab=prof_d2_J5.txt iters=40000; done ;;
valf) # float32 vs double on the identical formation seed
      CUDA_VISIBLE_DEVICES=$g ./grid  mode=evolve bc=per init=noise pin=1 d=3 n=256 h=0.5 rho=1e-3 smooth=320 seed=1 T=400 out=50 Rc=30
      CUDA_VISIBLE_DEVICES=$g ./gridf mode=evolve bc=per init=noise pin=1 d=3 n=256 h=0.5 rho=1e-3 smooth=320 seed=1 T=400 out=50 Rc=30
      CUDA_VISIBLE_DEVICES=$g ./grid  mode=relax d=3 n=60 h=1.0 bc=oct tail=1 J=38.39578 tab=prof_d3_J38.4.txt iters=30000 every=10000 ;;
b3)   for rho in 1e-3 1e-4 1e-2; do
        F d=3 n=512 h=1.0 rho=$rho smooth=1280 seed=1 T=6000 cg=16 cgfile=cgb_d3_$rho.bin; done
      F d=3 n=512 h=1.0 rho=1e-3 smooth=1280 seed=2 T=6000 cg=16 cgfile=cgb_d3_1e-3_s2.bin
      F d=3 n=512 h=1.0 rho=1e-3 smooth=1280 seed=1 T=6000 noatt=1 cg=16 cgfile=cgb_d3_1e-3_noatt.bin
      F d=3 n=512 h=1.0 rho=1e-4 smooth=1280 seed=2 T=6000 cg=16 cgfile=cgb_d3_1e-4_s2.bin
      F d=3 n=256 h=1.0 rho=1e-3 smooth=1280 seed=1 T=6000 cg=8 cgfile=cgb_d3_1e-3_L256.bin
      F d=3 n=512 h=0.5 rho=1e-3 smooth=320  seed=1 T=3000 cg=16 cgfile=cgb_d3_1e-3_h05.bin ;;
b4)   for rho in 1e-4 1e-3 1e-5; do
        F d=4 n=112 h=1.5 rho=$rho smooth=569 seed=1 T=6000 cg=14 cgfile=cgb_d4_$rho.bin; done
      F d=4 n=112 h=1.5 rho=1e-4 smooth=569 seed=2 T=6000 cg=14 cgfile=cgb_d4_1e-4_s2.bin
      F d=4 n=112 h=1.5 rho=1e-4 smooth=569 seed=1 T=6000 noatt=1 cg=14 cgfile=cgb_d4_1e-4_noatt.bin
      F d=4 n=112 h=1.0 rho=1e-4 smooth=1280 seed=1 T=4000 cg=14 cgfile=cgb_d4_1e-4_h1.bin ;;
b3x)  for sd in 3 4 5; do
        F d=3 n=512 h=1.0 rho=1e-3 smooth=1280 seed=$sd T=6000 cg=16 cgfile=cgb_d3_1e-3_s$sd.bin; done
      for sd in 3 4; do
        F d=3 n=512 h=1.0 rho=1e-4 smooth=1280 seed=$sd T=8000 cg=16 cgfile=cgb_d3_1e-4_s$sd.bin; done
      F d=3 n=512 h=1.0 rho=3e-4 smooth=1280 seed=1 T=8000 cg=16 cgfile=cgb_d3_3e-4.bin
      F d=3 n=512 h=1.0 rho=1e-4 smooth=320  seed=1 T=8000 cg=16 cgfile=cgb_d3_1e-4_xi4.bin
      F d=3 n=512 h=1.0 rho=1e-4 smooth=5000 seed=1 T=8000 cg=16 cgfile=cgb_d3_1e-4_xi32.bin ;;
b2)   for rho in 1e-3 1e-4 1e-2; do
        F d=2 n=1024 h=1.0 rho=$rho smooth=1280 seed=1 T=12000 cg=16 cgfile=cgb_d2_$rho.bin; done
      F d=2 n=1024 h=1.0 rho=1e-3 smooth=1280 seed=1 T=12000 noatt=1 cg=16 cgfile=cgb_d2_1e-3_noatt.bin
      F d=2 n=1024 h=1.0 rho=1e-3 smooth=1280 seed=2 T=12000 cg=16 cgfile=cgb_d2_1e-3_s2.bin
      F d=2 n=2048 h=1.0 rho=1e-3 smooth=1280 seed=1 T=12000 cg=32 cgfile=cgb_d2_1e-3_L2048.bin ;;
esac
echo BIGDONE $w
