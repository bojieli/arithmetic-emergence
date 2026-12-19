set -eu
cd /public-tools/r488
mkdir started
for i in $(seq 0 $(($1-1))); do
 nohup bash driver.sh "$i" "$2" >gpu$i.log 2>&1 </dev/null &
 echo "$i $!" | tee -a started/pids
done
sleep 2
