set -eu
cd /public-tools/r494
mkdir started
for i in $(seq 0 $(($1-1)));do
 nohup bash driver.sh $i $1 >gpu$i.log 2>&1 </dev/null &
 echo $i $! >>started/pids
done
