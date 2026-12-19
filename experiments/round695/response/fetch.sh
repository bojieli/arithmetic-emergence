set -eu
for pair in cloudml2:main cloudml4:random;do
 h=${pair%:*};n=${pair#*:}
 (mier-connect ssh "$h" -- "cd /public-tools/r695/$n && head -n \$(wc -l <$n.txt) $n.txt" >"$n.tmp" && if test -s "$n.tmp";then mv "$n.tmp" "$n.txt";fi)&
done
wait
