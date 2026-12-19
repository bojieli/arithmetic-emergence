set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/power389.XXXXXXXX')
echo "$d">host
COPYFILE_DISABLE=1 tar cf - build.py -C ../../round388/neutral simulate.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && python3 build.py && python3 -m py_compile power.py"
ssh cloudml "cd $d;export OPENBLAS_NUM_THREADS=1;for p in 4 6;do for c in .1 1 10;do for seed in 0 1;do nohup python3 power.py \$c \$seed .0625 \$p >p\${p}_\${c}_\$seed.dat 2>&1 </dev/null & done;done;done;nohup python3 power.py 1 0 .03125 6 >fine.dat 2>&1 </dev/null & nohup python3 power.py 0 0 .0625 6 >zero.dat 2>&1 </dev/null & cat power.py" >power.py
