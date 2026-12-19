set -eu
for i in 3 4 5;do (
 if [ "$i" = 3 ];then py=/public-tools/r410/py;else py=/public-tools/r488/py;fi
 for r in 503 518;do
 dir=/public-tools/r$r
 dest=r${r}_$i
 mkdir -p "$dest"
 mier-connect ssh cloudml$i -- "cd $dir; PYTHONPATH=$py OPENBLAS_NUM_THREADS=1 python3 reduce.py; ls *.trace.npz 2>/dev/null" >"$dest/present"
 for f in $(sort -u "$dest/present");do
 if [ ! -s "$dest/$f" ];then scp -O "cloudml$i:$dir/$f" "$dest/$f";fi
 done
 done
) & done;wait
../../round408/clocks/.venv/bin/python fit.py >fits.txt
