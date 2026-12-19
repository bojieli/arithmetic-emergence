set -eu
host=$1;g=$2;f=${3}_1e-05
tar cf - "$f.bin" | mier-connect ssh "$host" -- "cd /public-tools/r669 && test ! -e ${f}_.05.txt && tar xkf - && test \$(nvidia-smi -i $g --query-gpu=memory.used --format=csv,noheader,nounits) -lt 50 && (export CUDA_VISIBLE_DEVICES=$g; nohup ./radial 1 .05 10000000 < $f.bin >${f}_.05.txt 2>gpu$g.log & echo \$! >>morepids)"
