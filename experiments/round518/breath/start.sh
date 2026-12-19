set -eu
cd /public-tools/r518
mkdir started
ln -sf ../r503/evolve .
ln -sf ../r494/mixed.npz .
ln -sf ../r494/pure.npz .
for i in $(seq 0 $(($1-1)));do
 nohup bash lane.sh $i $1 >gpu$i.log 2>&1 </dev/null &
 echo $i $! >>started/pids
done
