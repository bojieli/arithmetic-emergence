#!/bin/bash
# round420 V5/P7: y-residue (transverse) growth rate of round412's d=3 lumps on a full 3-d grid,
# 125-component evolution. Target (round412 sparse scan, j=1):
#   w=0.37 -> 0 ; 0.3617771 -> 0.015569 ; 0.3548355 -> 0.030878 ; 0.345 -> ~0.048 ;
#   0.34 -> 0.046064 ; 0.32 -> 0.038548 ; 0.30 -> 0.007141 ; 0.2701 -> 0 ; 0.39459 -> 0
cd /public-tools/grid420
g=$1; part=$2
run(){ CUDA_VISIBLE_DEVICES=$g ./lift d=3 "$@" ; }
case $part in
1) for s in "prof_d3_lab1.6.txt 0.3617771" "prof_d3_lab1.7.txt 0.3548355" "prof_d3_lab1.9.txt 0.34"; do
     set -- $s; run n=120 h=0.5 tab=$1 om=$2 eps=1e-3 T=800 out=10; done ;;
2) for s in "prof_d3_lab1.5.txt 0.37" "prof_d3_J93.46.txt 0.300045867" "prof_d3_J38.3958.txt 0.394586471"; do
     set -- $s; run n=120 h=0.5 tab=$1 om=$2 eps=1e-3 T=800 out=10; done ;;
3) for s in "prof_d3_lab1.8.txt 0.345" "prof_d3_J70.txt 0.328052236" "prof_d3_J135.txt 0.270118604"; do
     set -- $s; run n=120 h=0.5 tab=$1 om=$2 eps=1e-3 T=800 out=10; done ;;
4) # convergence: eps and spacing/box independence of the rate at the two control points
   run n=120 h=0.5 tab=prof_d3_lab1.6.txt om=0.3617771 eps=3e-3 T=600 out=10
   run n=120 h=0.5 tab=prof_d3_lab1.6.txt om=0.3617771 eps=3e-4 T=900 out=10
   run n=240 h=0.25 tab=prof_d3_lab1.6.txt om=0.3617771 eps=1e-3 T=600 out=10
   run n=160 h=0.5 tab=prof_d3_lab1.6.txt om=0.3617771 eps=1e-3 T=600 out=10
   run n=120 h=0.5 tab=prof_d3_lab1.7.txt om=0.3548355 eps=3e-3 T=600 out=10
   run n=240 h=0.25 tab=prof_d3_lab1.7.txt om=0.3548355 eps=1e-3 T=600 out=10 ;;
5) # nonlinear fate: long run deep inside the window, two seeds
   run n=120 h=0.5 tab=prof_d3_lab1.9.txt om=0.34 eps=1e-3 T=2500 out=10 seed=7
   run n=120 h=0.5 tab=prof_d3_lab1.9.txt om=0.34 eps=1e-3 T=2500 out=10 seed=11
   run n=120 h=0.5 tab=prof_d3_lab1.6.txt om=0.3617771 eps=1e-3 T=2500 out=10 seed=5 ;;
esac
echo TRANSDONE $part
