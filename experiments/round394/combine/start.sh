set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/combine394.XXXXXXXX')
echo "$d">host
COPYFILE_DISABLE=1 tar cf - mix.py -C ../../round390/source dynamic.py|ssh cloudml "cd $d && tar xf - 2>/dev/null"
ssh cloudml "cd $d;export OPENBLAS_NUM_THREADS=1;for a in \$(seq 4 12);do for b in \$(seq \$((a+1)) 13);do nohup python3 mix.py \$a \$b >pair\${a}_\$b.log 2>&1 </dev/null & done;done"
