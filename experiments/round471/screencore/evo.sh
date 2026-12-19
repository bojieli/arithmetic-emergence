set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for n in 1200 2400;do g++ -O3 -march=native -ffast-math -DSIDE=1 -DLEN=$n launch.cpp -o e$n;done
(for w in .33 .37;do for m in cw mass;do
for tag in switch d$m.5-120-4 d$m.5-120-6;do
 if [ "$w" = .33 ] && [ "$tag" = dmass.5-120-6 ];then continue;fi
 echo "$m $tag $w .25 .05 1200 60 150"
done;done;done
for tag in dcw.5-120-6 dmass.5-120-6;do
 m=cw;w=.33
 if [ "$tag" = dmass.5-120-6 ];then m=mass;w=.37;fi
 echo "$m $tag $w .25 .025 1200 60 150"
 echo "$m $tag $w .125 .025 1200 60 150"
 echo "$m $tag $w .25 .05 1200 95 150"
done) |xargs -n8 -P4 python3 evo.py
