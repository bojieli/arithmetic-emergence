set -eu
for h in cloudml cloudml4;do
 (mier-connect ssh "$h" -- 'cd /public-tools/r726;find . -name "*.txt" -size +1k | tar cf - -T -'|tar xf -)&
done
wait
