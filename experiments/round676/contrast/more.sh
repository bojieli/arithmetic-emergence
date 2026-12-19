set -eu
h=$1;g=$2;name=$3;bin=$4
echo "$*" >>plan.log
tar cf - $bin.bin | mier-connect ssh "$h" -- "cd /public-tools/r675 && mkdir $name && cd $name && tar xf - && cp $bin.bin init.bin && (export CUDA_VISIBLE_DEVICES=$g; nohup sh -c 'while :;do used=\$(nvidia-smi -i $g --query-gpu=memory.used --format=csv,noheader,nounits) && [ \"\$used\" -lt 50 ] && break;sleep 5;done;exec ../cube 80 4 .25 200000 1.15 220 .06 1' </dev/null >$name.txt 2>gpu.log & echo \$! >pid)"
