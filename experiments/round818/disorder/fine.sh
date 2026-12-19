set -eu
send(){
 host=$1;shift
 mier-connect ssh "$host" -- "cd /public-tools/r818 && while [ ! -s balanced_.50_.04_0_240.txt ] && [ '$host' = cloudml2 ];do sleep 5;done; set -- $*; while [ \$# -gt 0 ];do nohup sh worker.sh \$1 \$2 \$3 .02 </dev/null >fine\$1.log 2>&1 & echo \"\$1 \$! \$2 \$3 .02\" >>finepids;shift 3;done;cat finepids"
}
send cloudml2 0 walk0 0 1 walk0 .50 2 walk1 0 3 walk1 .50 7 balanced 0
