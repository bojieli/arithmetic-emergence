set -eu
for h in cloudml3 cloudml4;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r675;for p in */pid;do n=${p%/pid};echo "$n $(cat $p) $(wc -l < $n/$n.txt)" >&2;done;tar cf - */*.txt' |tar xf - --strip-components=1) &
done
wait
