set -eu
for h in cloudml3 cloudml4 cloudml5;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r750;for f in *.txt;do if test -f "$f";then echo "$f";echo "${f%.txt}.log";fi;done|tar cf - -T -'|tar xf -)&
done
wait
