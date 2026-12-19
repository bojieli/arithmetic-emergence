set -eu
get(){
 mier-connect ssh "$1" -- 'cd /public-tools/r751;for f in *.txt;do if test -f "$f";then echo "$f";echo "${f%.txt}.log";fi;done|tar cf - -T -'|tar xf - -C "$2"
}
get cloudml mixed &
get cloudml2 pure &
wait
for tag in mixed pure;do (cd "$tag";../../../round408/clocks/.venv/bin/python ../score.py >results.log;cat results.log);done
