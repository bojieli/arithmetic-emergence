set -eu
for m in .57 .64;do
 for g in 0 .0003 -.0003;do
  f=balanced_${m}_.02_${g}_240
  if test -s "$f.txt";then continue;fi
  mier-connect ssh cloudml3 -- "cd /public-tools/r874 && if test -s $f.txt;then tar cf - $f.npy $f.bank.npy $f.log $f.txt;else tar cf - -T /dev/null;fi" |tar xf -
 done
done
