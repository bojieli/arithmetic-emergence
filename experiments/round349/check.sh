#!/bin/bash
set -eu
cd "$(dirname "$0")"/..
export PYTHONDONTWRITEBYTECODE=1
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp round344/radiation/summary.txt "$d"/summary
cp round352/reversal/results.txt "$d"/turn
(cd round349/clock; python3 score.py > "$d"/clock; diff summary.log "$d"/clock)
sh round346/matter/replay.sh scores
sh round346/kick/replay.sh --score
sh round352/kickreverse/replay.sh --score
sh round352/maintenance/replay.sh scores
sh round352/hierarchy/replay.sh
sh round352/lifetime/replay.sh scores
(cd round352/disorder; shasum -a 256 -c outputs.sha256; for m in score bound certify; do python3 "$m.py" > "$d"/"$m"; diff "$m.txt" "$d"/"$m"; done)
sh round349/causal/replay.sh
bash round352/reversal/replay.sh
diff "$d"/turn round352/reversal/results.txt
sh round344/radiation/replay.sh
diff "$d"/summary round344/radiation/summary.txt
echo 'Replay checks passed'
