set -eu
for k in pp mp wp;do
 host=cloudml4
 if test "$1" = 240;then host=cloudml5;if test "$k" = pp;then host=cloudml2;fi;fi
 n=$((6*$2))
 f=uniform_${k}${1}_.04_1080_2
 mier-connect ssh "$host" -- "cd /public-tools/r928;if test -f $f.txt;then head -n $n $f.txt;else head -n $n $f.tmp;fi" >interim/$k$1.partial
 test "$(wc -l <interim/$k$1.partial)" -eq "$n"
 mv interim/$k$1.partial interim/$k$1
done
