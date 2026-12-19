set -eu
for t in weak mixed pure;do
 host=cloudml3
 if test "$t" = weak;then host=cloudml2;fi
 if test "$t" = pure;then host=cloudml4;fi
 mkdir -p "$t"
 mier-connect ssh "$host" -- "cd /public-tools/r823 && find . -name '*240.txt' -o -name '*240.log'|tar cf - -T -"|tar xf - -C "$t"
done
