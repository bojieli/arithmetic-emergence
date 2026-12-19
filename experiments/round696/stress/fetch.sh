set -eu
for pair in cloudml5:main cloudml5:random;do
 h=${pair%:*};n=${pair#*:}
 (mier-connect ssh "$h" -- "cd /public-tools/r696/$n && head -n \$(wc -l <$n.txt) $n.txt" >"$n.tmp" && if test -s "$n.tmp";then mv "$n.tmp" "$n.txt";fi)&
done
wait
