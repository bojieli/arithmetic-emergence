set -eu
ssh cloudml3 'cd /public-tools/r482; for pars in "1 240 4 1" ".5 240 4 -1" ".25 240 4 1" ".5 240 5 1" ".5 400 4 1"; do label=$(echo "$pars"|tr " " "_"); nohup env OPENBLAS_NUM_THREADS=1 python3 continue.py $pars >br$label.txt 2>&1 </dev/null & echo $!; done'
