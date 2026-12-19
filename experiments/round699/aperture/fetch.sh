set -eu
for pair in cloudml2:main80 cloudml3:random80 cloudml4:main160 cloudml5:random160;do
 h=${pair%:*};n=${pair#*:}
 (mier-connect ssh "$h" -- "cd /public-tools/r699/$n && head -n \$(wc -l <$n.txt) $n.txt" >"$n.tmp" && if test -s "$n.tmp";then mv "$n.tmp" "$n.txt";fi)&
done
wait
