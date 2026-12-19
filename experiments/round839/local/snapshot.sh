set -eu
for tag in weak mixed pure;do
 mkdir -p "$tag"
 for m in .32 .18 0;do
  p=balanced_${m}_.02_0_240
  if test -f "$tag/$p.txt" && test -f "$tag/$p.npy";then continue;fi
  mier-connect ssh cloudml3 -- "cd /public-tools/r839/$tag && if test -s $p.txt;then tar cf - $p.npy $p.txt;else tar cf - -T /dev/null;fi" |tar xf - -C "$tag"
 done
done
