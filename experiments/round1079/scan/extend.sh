set -eu
for h in cloudml2 cloudml4;do
 args='3 140 l200 .02 4 140 m200 .02'
 if [ "$h" = cloudml4 ];then args='2 140 p200 .02';fi
 mier-connect ssh "$h" -- "cd /public-tools/r1079 && set -- $args;while [ \$# -gt 0 ];do g=\$1; if [ ! -e \$g ] && [ \"\$(nvidia-smi -i \$g --query-gpu=memory.used --format=csv,noheader,nounits)\" -lt 50 ];then nohup sh worker.sh \$1 \$2 \$3 \$4 </dev/null >gpu\$g.log 2>&1 & echo \"\$1 \$2 \$3 \$4 \$!\" >>pids;fi;shift 4;done;cat pids"
done
