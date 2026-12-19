set -eu
for k in mm wm;do
 n=$((6*$2))
 mier-connect ssh "$3" -- "cd /public-tools/r920;head -n $n uniform_${k}${1}_.04_1080_2.tmp" >interim/$k$1.partial
 test "$(wc -l <interim/$k$1.partial)" -eq "$n"
 mv interim/$k$1.partial interim/$k$1
 if [ "$1" = 300 ];then set -- 300 "$2" cloudml5;fi
done
