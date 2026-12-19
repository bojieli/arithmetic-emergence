#!/bin/bash
# round420 GPU2 queue: y-residue transverse spectrum (125-component) + spatially non-radial perturbations
cd /public-tools/grid420
for p in 2 3 4; do ./trans.sh 2 $p > tr_$p.txt 2>&1; done
./pert.sh 2 in   > pt_in.txt   2>&1
./pert.sh 2 out  > pt_out.txt  2>&1
./pert.sh 2 amp  > pt_amp.txt  2>&1
./trans.sh 2 5   > tr_5.txt    2>&1
./pert.sh 2 long > pt_long.txt 2>&1
# extras: longer transverse runs, more seeds, finer grid
for s in 21 22 23; do
  CUDA_VISIBLE_DEVICES=2 ./lift d=3 n=120 h=0.5 tab=prof_d3_lab1.7.txt om=0.3548355 eps=1e-3 T=2000 out=10 seed=$s
done >> tr_x.txt 2>&1
CUDA_VISIBLE_DEVICES=2 ./lift d=3 n=240 h=0.25 tab=prof_d3_lab1.9.txt om=0.34 eps=1e-3 T=1500 out=10 >> tr_x.txt 2>&1
CUDA_VISIBLE_DEVICES=2 ./lift d=3 n=200 h=0.5 tab=prof_d3_J93.46.txt om=0.300045867 eps=1e-3 T=2500 out=10 >> tr_x.txt 2>&1
CUDA_VISIBLE_DEVICES=2 ./lift d=3 n=120 h=0.5 tab=prof_d3_lab2.1.txt om=0.32 eps=1e-3 T=1500 out=10 >> tr_x.txt 2>&1
./pert.sh 2 in  > pt_in2.txt  2>&1
./pert.sh 2 out > pt_out2.txt 2>&1
echo Q2DONE
