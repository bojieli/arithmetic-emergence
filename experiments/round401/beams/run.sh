set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/beams401.XXXXXXXX')
echo "$d">host
ssh cloudml "cd $d;cat >test.py;export OPENBLAS_NUM_THREADS=1;for r in 0 1 2;do for h in 1 .5 .25 .125;do for dt in .25 .125;do nohup python3 test.py \$r \$h \$dt >b\${r}_\${h}_\$dt.txt 2>&1 </dev/null & done;done;done" <test.py
