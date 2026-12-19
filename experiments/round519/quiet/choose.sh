set -eu
sh rank.sh
test "$(wc -l <grid.log)" -eq 308
p=$(head -1 rank.txt|cut -d' ' -f1)
echo "$p" >selected.txt
tar -cf - chosen.py selected.txt|mier-connect ssh cloudml 'cd /public-tools/r519; tar -xf -; p=$(cat selected.txt); for gpu in 2 3; do w=0.407; if [ "$gpu" = 2 ];then w=0.394591845;fi; nohup env TMPDIR=$PWD CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 python3 chosen.py $w $p >c$gpu.log 2>&1 </dev/null & echo $!;done'
mier-connect ssh cloudml 'cd /public-tools/r519; p=$(cat selected.txt);tar -cf - g_${p}_*.npz'|tar -xf -
