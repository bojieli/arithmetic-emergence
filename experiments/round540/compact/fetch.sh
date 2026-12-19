set -eu
case "$1" in
260) dest=.; host=/public-tools/r540;;
300) dest=far; host=/public-tools/r540/far;;
*) exit 2;;
esac
test -f "$dest/predictions.csv"
files=$(mier-connect ssh cloudml2 "cd $host;ls *.npz | grep -E '^([ab]|w)_'")
missing=""
for file in $files; do [ -f "$dest/data/$file" ] || missing="$missing $file"; done
if [ -n "$missing" ];then mier-connect ssh cloudml2 "cd $host; tar cf - $missing"|tar -C "$dest/data" -xf -;fi
mier-connect ssh cloudml2 "cd $host;cat log">"$dest/log"
../../round417/relational/.venv/bin/python score.py "$1"
