#!/bin/bash
# round420 GPU3 queue: d=3 formation (primary, pinned) and d=3 pair collisions
cd /public-tools/grid420
./form.sh 3 d3p     > fm_d3p.txt     2>&1
./form.sh 3 d3p2    > fm_d3p2.txt    2>&1
./form.sh 3 d0      > fm_d0.txt      2>&1
./pair.sh 3 head    > pr_head.txt    2>&1
./form.sh 3 d3pconv > fm_d3pconv.txt 2>&1
./pair.sh 3 head2   > pr_head2.txt   2>&1
./form.sh 3 d3b     > fm_d3b.txt     2>&1
./form.sh 3 d3c     > fm_d3c.txt     2>&1
# extras: more seeds and longer times at the two densities that form objects
for sd in 4 5 6 7; do
  CUDA_VISIBLE_DEVICES=3 ./grid mode=evolve bc=per init=noise out=10 Rc=30 nb=60 drb=1.0 \
    d=3 n=256 h=0.5 rho=1e-2 smooth=320 seed=$sd T=6000 pin=1 cg=8 cgfile=cg_d3p_1e-2_s$sd.bin
done >> fm_d3x.txt 2>&1
for sd in 4 5; do
  CUDA_VISIBLE_DEVICES=3 ./grid mode=evolve bc=per init=noise out=10 Rc=30 nb=60 drb=1.0 \
    d=3 n=256 h=0.5 rho=1e-3 smooth=320 seed=$sd T=8000 pin=1 cg=8 cgfile=cg_d3p_1e-3_s$sd.bin
done >> fm_d3x.txt 2>&1
echo Q3DONE
