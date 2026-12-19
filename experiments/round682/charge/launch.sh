set -eu
mier-connect ssh cloudml2 -- 'set -eu
cd /public-tools/r682
test -x charge && test ! -e pids
for pair in 889473:0.407 889560:0.412;do
 p=${pair%:*}
 test "$(readlink /proc/$p/cwd)" = /tmp/r477
 tr "\0" " " < /proc/$p/cmdline|grep -F "python3 native.py --out runs/wideY${pair#*:} --N 256 --NY 5"
done
kill -TERM 889473 889560
for item in 3:main:.06 4:bare:0;do
 g=${item%%:*};rest=${item#*:};name=${rest%:*}
 while [ "$(nvidia-smi -i "$g" --query-gpu=memory.used --format=csv,noheader,nounits)" -gt 50 ];do sleep 2;done
 export CUDA_VISIBLE_DEVICES=$g
 nohup ./charge 80 4 .25 40000 1.15 220 "${item##*:}" 1 </dev/null >$name.txt 2>$name.log &
 echo "$g $!" >>pids
done
cat pids'
