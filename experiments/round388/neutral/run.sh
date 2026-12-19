set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/mass388.XXXXXXXX')
echo "$d">host
COPYFILE_DISABLE=1 tar cf - build.py -C ../../round384/boost test.py |ssh cloudml "cd $d && tar xf - 2>/dev/null && python3 build.py && python3 -m py_compile simulate.py"
ssh cloudml "cd $d;export OPENBLAS_NUM_THREADS=1;for mu in 0 .125 .25 .5 1 2;do for seed in 0 1;do nohup python3 simulate.py \$mu \$seed .0625 >m\${mu}_\$seed.dat 2>&1 </dev/null & done;done;for mu in 0 1;do nohup python3 simulate.py \$mu 0 .03125 >fine\$mu.dat 2>&1 </dev/null & done;cat simulate.py" >simulate.py
