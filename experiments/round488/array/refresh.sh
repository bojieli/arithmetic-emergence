set -eu
for h in cloudml4 cloudml5; do
 mier-connect ssh "$h" -- 'cd /public-tools/r488 && PYTHONPATH=py python3 score.py' >"$h.tmp"
 test -s "$h.tmp"
 mv "$h.tmp" "$h.txt"
done
cat cloudml4.txt cloudml5.txt
