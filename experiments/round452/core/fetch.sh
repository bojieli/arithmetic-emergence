set -eu
for name in "$@"; do
 ssh cloudml3 "cd /public-tools/r452/runs && cat $name.args.json && echo && cat $name.light.jsonl" >"$name.tmp"
 python3 score.py "$name.tmp" >"$name.txt"
 mv "$name.tmp" "$name.jsonl"
 cat "$name.txt"
done
