set -eu
for pair in cloudml3:medium cloudml5:random cloudml5:main;do
 h=${pair%:*};n=${pair#*:}
 (mier-connect ssh "$h" -- "cd /public-tools/r688/$n && head -n \$(wc -l <$n.txt) $n.txt" >"$n.tmp" && if test -s "$n.tmp";then mv "$n.tmp" "$n.txt";fi)&
done
wait
