set -eu
for host in cloudml2 cloudml3;do
 cat init.py|mier-connect ssh "$host" -- 'cd /public-tools/r836 || exit 1
 while read g pid law tag h;do
  if kill -0 "$pid" 2>/dev/null || test -e "uniform_${tag}_.04_720_2.tmp" || test -e "uniform_${tag}_.04_720_2.txt";then exit 1;fi
 done <pids
 if ! test -f initial.py;then mv init.py initial.py || exit 1;fi; cat >init.py && grep -q "T+250" init.py || exit 1
 while read g pid law tag h;do
  mv gpu$g.log pilot$g.log
  mv uniform_${tag}_.04_2_2.tmp failed_${tag}.tmp
  nohup sh worker.sh "$g" "$law" "$tag" "$h" </dev/null >gpu$g.log 2>&1 & echo "$g $! $tag" >>resumed
 done <pids
 cat resumed'
done
