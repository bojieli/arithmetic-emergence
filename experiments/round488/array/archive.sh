set -eu
for pair in cloudml3:487 cloudml4:488 cloudml5:488; do
 h=${pair%:*}
 d=${pair#*:}
 mkdir -p "$h/runs"
 mier-connect ssh "$h" -- "cd /public-tools/r$d; tar czf - runs/*.args.json runs/*.npy runs/*.light.jsonl" >"$h.tar.tmp"
 tar xzf "$h.tar.tmp" -C "$h"
 (cd "$h" && ../../../round408/clocks/.venv/bin/python ../score.py) >"$h.local"
done
