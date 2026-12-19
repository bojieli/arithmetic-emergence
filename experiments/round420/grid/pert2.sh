#!/bin/bash
# round420 5a: spatially non-radial perturbations of relaxed d=3 lumps, inside and outside round412's
# 52 < J < 95 transverse window.  bc=box so that odd (l=1) perturbations are not projected out.
cd /public-tools/grid420
g=$1; part=$2; BIN=${BIN:-./gridf}
P(){ CUDA_VISIBLE_DEVICES=$g $BIN mode=evolve d=3 bc=box tail=1 init=radial n=${NP:-112} h=${HP:-1.0} \
      out=10 Rc=30 nb=60 drb=1.0 cgout=400 "$@" ; }
# J : profile : omega  (round412 R=300 h=0.25 branch)
set_in="prof_d3_J53.7529.txt:0.361947548 prof_d3_J56.3718.txt:0.354835505 prof_d3_J70.txt:0.328052236 prof_d3_J93.46.txt:0.300045867"
set_out="prof_d3_J20.txt:0.41039304 prof_d3_J38.3958.txt:0.394586471 prof_d3_lab1.5.txt:0.37 prof_d3_J135.txt:0.270118604 prof_d3_J200.txt:0.242336183 prof_d3_J400.txt:0.200565632"
case $part in
in)  for s in $set_in;  do t=${s%%:*}; w=${s##*:}
       for pp in l1:0.03 l2:0.03 m2:0.03 rand:0.03; do P tab=$t om=$w pert=$pp T=2000; done; done ;;
out) for s in $set_out; do t=${s%%:*}; w=${s##*:}
       for pp in l1:0.03 l2:0.03 m2:0.03 rand:0.03; do P tab=$t om=$w pert=$pp T=2000; done; done ;;
amp) # amplitude and resolution independence at two charges
     for s in prof_d3_J56.3718.txt:0.354835505 prof_d3_J38.3958.txt:0.394586471; do t=${s%%:*}; w=${s##*:}
       P tab=$t om=$w pert=l2:0.01 T=2000
       P tab=$t om=$w pert=l2:0.10 T=2000
       CUDA_VISIBLE_DEVICES=$g ./grid mode=evolve d=3 bc=box tail=1 init=radial n=320 h=0.35 out=10 \
         Rc=30 nb=60 drb=1.0 cgout=400 tab=$t om=$w pert=l2:0.03 T=2000
       CUDA_VISIBLE_DEVICES=$g ./grid mode=evolve d=3 bc=box tail=1 init=radial n=288 h=0.5 out=10 \
         Rc=30 nb=60 drb=1.0 cgout=400 tab=$t om=$w pert=l2:0.03 T=2000
     done ;;
long) # unperturbed long runs (V4) and the strongest perturbations held for a long time
     P tab=prof_d3_J38.3958.txt om=0.394586471 T=6000
     P tab=prof_d3_J56.3718.txt om=0.354835505 T=6000
     P tab=prof_d3_J56.3718.txt om=0.354835505 pert=rand:0.10 T=6000
     P tab=prof_d3_J135.txt om=0.270118604 pert=rand:0.10 T=6000 ;;
esac
echo PERTDONE $part
