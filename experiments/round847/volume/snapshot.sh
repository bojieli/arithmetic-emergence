set -eu
for m in .48 .40 .25 0;do
 p=balanced_${m}_.02_0_240
 if test -f "$p.txt" && test -f "$p.npy";then continue;fi
 mier-connect ssh cloudml5 -- "cd /public-tools/r847 && if test -s $p.txt;then tar cf - $p.npy $p.log $p.txt;else tar cf - -T /dev/null;fi" |tar xf -
done
