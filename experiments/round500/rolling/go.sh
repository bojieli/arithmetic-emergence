set -eu
cd /public-tools/r494
mkdir rolling
for i in $(seq 0 $(($1-1)));do
 nohup bash lane.sh $i $1 >rolling/gpu$i.log 2>&1 </dev/null &
 echo $i $! >>rolling/pids
done
