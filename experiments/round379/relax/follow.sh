set -eu
r=$1
d=$(cat host$r)
j=$(cat queue$r)
echo "$j" >queue$r
COPYFILE_DISABLE=1 tar cf - protocol.md queue.py launch.py | ssh cloudml "cd '$j' && tar xf - 2>/dev/null && cp '$d'/vary '$d'/profile2[04].bin . && export OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=$((r+1)) END=\$((\$(stat -c %Y '$d/vary')+43200)) && { nohup bash -ec 'until test -f $d/DONE;do test \$(date +%s) -lt \$END || exit; sleep 5;done; cp $d/t*.dat $d/t*.json .; python3 queue.py $r && touch DONE' >log 2>&1 </dev/null & }"
