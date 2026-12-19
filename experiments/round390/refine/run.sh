set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/refine390.XXXXXXXX')
echo "$d">host
sed 's/run(32,1,seed=/run(32,float(sys.argv[4]),box=12,seed=/' ../../round388/neutral/simulate.py >refine.py
ssh cloudml "cd $d;cat >refine.py" <refine.py
ssh cloudml "cd $d;export OPENBLAS_NUM_THREADS=1; for h in 1 .5 .25;do for dt in .0625 .03125; do nohup python3 refine.py 0 0 \$dt \$h >h\${h}_\$dt.dat 2>&1 </dev/null & done;done"
