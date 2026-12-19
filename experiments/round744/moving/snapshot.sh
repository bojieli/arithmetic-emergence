set -eu
for host in cloudml3 cloudml4 cloudml5;do
 (mier-connect ssh "$host" -- 'cd /public-tools/r744; for f in *_240.txt;do echo "$f";echo "${f%.txt}.log";done|tar cf - -T -' | tar xf -)&
done
wait
