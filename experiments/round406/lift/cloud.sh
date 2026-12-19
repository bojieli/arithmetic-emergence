set -eu
export OPENBLAS_NUM_THREADS=1
python3 make.py
python3 cloud.py
g++ -O3 -march=native cloud.cpp -o cloud
for a in 1.0 1.2;do for shape in base dirty gauss;do for mode in 0 1 2;do
 for h in 0.5 0.25;do
 if [ "$shape" = dirty ] && [ "$mode" != 1 ];then continue;fi
 f=c${shape}_${a}_${mode}_${h}
 ./cloud $h .05 $mode ${shape}_${a}_${h}.bin >$f.tmp && mv $f.tmp $f.dat &
 done
done;done;done
wait
wc -l c*.dat
