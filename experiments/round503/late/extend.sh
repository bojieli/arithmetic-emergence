set -eu
cd /public-tools/r503
mkdir period
sed '/^for cfg/cfor cfg in [(2100,1.5,.05,70)]:run(*cfg)' run.py >period.py
for i in $(seq 0 $(($1-1)));do
 nohup bash extend_lane.sh $i $1 >period/gpu$i.log 2>&1 </dev/null &
 echo $i $! >>period/pids
done
