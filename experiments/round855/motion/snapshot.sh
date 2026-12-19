set -eu
for m in .48 .40;do
 h=cloudml2; if [ "$m" = .40 ];then h=cloudml3;fi
 for g in .0003 -.0003;do
  p=balanced_${m}_.02_${g}_240
  if test -f "$p.txt" && test -f "$p.npy";then continue;fi
  mier-connect ssh "$h" -- "cd /public-tools/r855 && if test -s $p.txt;then tar cf - $p.npy $p.log $p.txt;else tar cf - -T /dev/null;fi" |tar xf -
 done
done
