set -eu
cd /public-tools/r518
mkdir transfer
for i in $(seq 0 $(($1-1)));do
 nohup bash speed_lane.sh $i $1 >transfer/gpu$i.log 2>&1 </dev/null &
 echo $i $! >>transfer/pids
done
