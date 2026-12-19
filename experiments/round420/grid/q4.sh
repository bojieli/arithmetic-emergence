#!/bin/bash
# round420 GPU4 queue: d=4 and d=2 formation, the ambient-rho threshold test, orbits
cd /public-tools/grid420
./form.sh 4 d4p    > fm_d4p.txt    2>&1
./pair.sh 4 d4well > pr_d4well.txt 2>&1
./pair.sh 4 d3well > pr_d3well.txt 2>&1
./form.sh 4 d2p    > fm_d2p.txt    2>&1
./form.sh 4 d4p2   > fm_d4p2.txt   2>&1
./pair.sh 4 orbit  > pr_orbit.txt  2>&1
./pair.sh 4 d4pair > pr_d4pair.txt 2>&1
# extras
for y in 0.7 0.65 0.55; do
  CUDA_VISIBLE_DEVICES=4 ./grid mode=evolve bc=per init=radial pin=1 out=10 Rc=30 nb=60 drb=1.0 \
    d=4 n=96 h=1.0 tab=prof_d4_J2200.txt om=0.358729214 ybg=$y T=2500
done >> pr_d4wx.txt 2>&1
for sd in 4 5 6; do
  CUDA_VISIBLE_DEVICES=4 ./grid mode=evolve bc=per init=noise out=10 Rc=30 nb=60 drb=1.0 \
    d=4 n=96 h=1.0 rho=1e-3 smooth=160 seed=$sd T=4000 pin=1 cg=8 cgfile=cg_d4p_1e-3_s$sd.bin
done >> fm_d4x.txt 2>&1
for sd in 4 5 6; do
  CUDA_VISIBLE_DEVICES=4 ./grid mode=evolve bc=per init=noise out=10 Rc=30 nb=60 drb=1.0 \
    d=2 n=1024 h=0.5 rho=1e-2 smooth=320 seed=$sd T=10000 pin=1 cg=8 cgfile=cg_d2p_1e-2_s$sd.bin
done >> fm_d2x.txt 2>&1
echo Q4DONE
