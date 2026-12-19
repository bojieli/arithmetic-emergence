set -eu
send(){
 host=$1;gpu=$2;profile=$3;law=$4;prior=$5
 dir=/public-tools/r599/$law
 mier-connect ssh "$host" -- "mkdir -p /public-tools/r599 && mkdir $dir && cd $dir && ln -s /public-tools/$prior/$profile.npz . && test -s $profile.npz"
 scp -O long.py "$law/evolve.cu" "$host:$dir/"
 mier-connect ssh "$host" -- "cd $dir && /usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve && test \"\$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits)\" -lt 50 && (export OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=$gpu; if test -d /public-tools/r488/py;then export PYTHONPATH=/public-tools/r488/py;fi;nohup python3 -u long.py $profile rest 0 1 .025 >run.log 2>&1 </dev/null & echo \$! >pid;cat pid)"
}
send cloudml3 2 mixed native r592 &
send cloudml4 4 pure alt r595 &
send cloudml4 5 pure native r592 &
send cloudml5 1 mixed alt r595 &
wait
