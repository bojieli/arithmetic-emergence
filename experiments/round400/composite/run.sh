set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/composite400.XXXXXXXX')
echo "$d">host
COPYFILE_DISABLE=1 tar cf - sums.py sample.py protocol.md|ssh cloudml "cd $d;tar xf - 2>/dev/null;export OPENBLAS_NUM_THREADS=1;for n in 128 256 512 1024;do nohup python3 sums.py \$n >s\$n.dat 2>&1 </dev/null & done;nohup python3 sample.py >sample.txt 2>&1 </dev/null &"
