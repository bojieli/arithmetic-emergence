set -eu
cd /public-tools/r494
mkdir long
for i in $(seq 0 $(($1-1)));do
 nohup bash follow.sh $i $1 >long/gpu$i.log 2>&1 </dev/null &
 echo $i $! >>long/pids
done
