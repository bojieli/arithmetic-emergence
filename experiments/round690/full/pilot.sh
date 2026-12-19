set -eu
mier-connect ssh cloudml -- 'cd /public-tools/r690 && test ! -e pilot.pid && (export CUDA_VISIBLE_DEVICES=1;nohup sh -ec "for p in axis:0:0 plus:1:.05 minus:1:-.05;do n=\${p%%:*};s=\${p#*:};./cube 32 10 .5 1500 1.15 220 .06 1 \${s%:*} \${s#*:} >\${n}_gpu.txt;done" </dev/null >pilot.log 2>&1 & echo $! >pilot.pid)'
