set -eu
cd /public-tools/r494
mkdir shifted
for i in $(seq 0 $(($1-1)));do
 nohup bash shift.sh $i $1 >shifted/gpu$i.log 2>&1 </dev/null &
 echo $i $! >>shifted/pids
done
