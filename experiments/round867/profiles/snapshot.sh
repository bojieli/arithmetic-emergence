set -eu
for tag in mixed pure;do
 for g in 0 .0003 -.0003;do
  f=${tag}/balanced_.48_.02_${g}_240
  if test -s "$f.txt";then continue;fi
  mier-connect ssh cloudml3 -- "cd /public-tools/r867 && if test -s $f.txt;then tar cf - $f.npy $f.bank.npy $f.txt;else tar cf - -T /dev/null;fi" |tar xf -
 done
done
