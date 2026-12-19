set -eu
../../round408/clocks/.venv/bin/python bench.py >bench.log
mier-connect ssh cloudml2 -- 'set -eu
cd /public-tools/r684
test -x fast && test ! -e fastpids
for p in 927489 927498 927611; do
 test "$(readlink /proc/$p/cwd)" = /public-tools/r684
 ps -p "$p" -o args=|grep -E "radial 1 .05|./radial 1 .05"
done
kill -TERM 927489 927498 927611
for job in 3:gaussian_1e-05:40000000 4:boost:40000000 7:weak_1e-05:55000000;do
 g=${job%%:*};q=${job#*:};name=${q%:*}
 export CUDA_VISIBLE_DEVICES=$g
 nohup sh -c "while :;do u=\$(nvidia-smi -i $g --query-gpu=memory.used --format=csv,noheader,nounits) && [ \"\$u\" -lt 50 ] && break;sleep 5;done;exec ./fast 1 .05 ${job##*:}" <$name.bin >fast_$name.txt 2>fast_$name.log &
 echo "$g $!" >>fastpids
done
cat fastpids'
