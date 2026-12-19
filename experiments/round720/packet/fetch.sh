set -eu
for h in cloudml4 cloudml3; do (mier-connect ssh "$h" -- 'cd /public-tools/r720;tar cf - *.bin'|tar xf -)&done
wait
