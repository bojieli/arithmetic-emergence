set -eu
for i in 3 4 5;do (
 if [ "$i" = 3 ];then py=/public-tools/r410/py;else py=/public-tools/r488/py;fi
 for r in 503 518;do
 dir=/public-tools/r$r
 dest=r${r}_$i
 mkdir -p "$dest"
 scp -O reduce.py cloudml$i:$dir/
 mier-connect ssh cloudml$i -- "cd $dir; PYTHONPATH=$py OPENBLAS_NUM_THREADS=1 python3 reduce.py; ls *.trace.npz 2>/dev/null|wc -l"
 scp -O "cloudml$i:$dir/*.trace.npz" "$dest/" || true
 done
) & done;wait
