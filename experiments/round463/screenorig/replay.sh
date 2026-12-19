set -eu
sh job.sh
for m in mass cw;do
 ./e5_600 $m orig .25 .05 5e-7 200 110 > ${m}half.txt &
done
wait
sh extra.sh
sh control.sh
python3 score.py >score.log
