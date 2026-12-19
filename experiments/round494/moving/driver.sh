set -eu
export CUDA_VISIBLE_DEVICES=$1 PYTHONPATH=/public-tools/r488/py
read -r pid tag < <(cat /public-tools/r488/started/last$1; echo)
if [ "$2" = 8 ];then
 if [ "$1" -lt 4 ];then family=pure;else family=mixed;fi
 if [ -d /proc/$pid ];then
 test "$(readlink /proc/$pid/cwd)" = /public-tools/r488
 test "$(tr '\0' '\n' </proc/$pid/cmdline|head -4|paste -sd' ')" = "python3 clock.py --out $tag"
 [[ $tag == runs/*_halfseed ]]
 kill -TERM "$pid"
 fi
else family=weak;fi
while [ -d /proc/$pid ] && [ "$(readlink /proc/$pid/cwd)" = /public-tools/r488 ];do sleep 3;done
sleep 2
test "$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 100000
modes=(rest boost kick slow)
mode=${modes[$(($1%4))]}
for cfg in '192 1 .1' '192 1 .05' '256 .75 .05';do
 python3 -u run.py $family $mode $cfg runs/${family}_${mode}_${cfg// /_}
done
