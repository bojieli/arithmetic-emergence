set -eu
host=$1;shift
files=''
for arg;do case "$arg" in a*) files="$files ${arg}_1e-05.bin";; esac;done
tar cf - $files | mier-connect ssh "$host" -- 'cd /public-tools/r668 && tar xkf -'
while [ $# -gt 0 ];do
 g=$1;f=${2}_1e-05;shift 2
 mier-connect ssh "$host" -- "cd /public-tools/r668 && test ! -e ${f}_.05.txt && (export CUDA_VISIBLE_DEVICES=$g; nohup sh -c 'while [ \"\$(nvidia-smi -i $g --query-gpu=memory.used --format=csv,noheader,nounits)\" -ge 50 ]; do sleep 10;done;exec ./radial 1 .05 10000000' < $f.bin >${f}_.05.txt 2>g$g.log & echo \$! >>morepids)"
done
