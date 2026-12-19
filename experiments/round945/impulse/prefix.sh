set -eu
for k in low high;do
 for q in l m p;do
  host=cloudml2
  if test "$k$q" = highp;then host=cloudml4;fi
  f=${k}_${q}200_.04_720_2
  if test -f "interim/$f.txt";then continue;fi
  mier-connect ssh "$host" -- "cd /public-tools/r945; if test -f $f.txt;then head -n 4278 $f.txt;elif test -f $f.tmp && test \$(wc -l <$f.tmp) -ge 4279;then head -n 4278 $f.tmp;fi" >interim/$f.partial
  if test "$(wc -l <interim/$f.partial)" -eq 4278;then mv interim/$f.partial interim/$f.txt;fi
 done
done
