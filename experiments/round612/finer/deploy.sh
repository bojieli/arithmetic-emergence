set -eu
send(){
 host=$1;p=$2;law=$3;prev=$4;shift 4
 dir=/public-tools/r612/$law
 mier-connect ssh "$host" -- "mkdir -p /public-tools/r612 && mkdir $dir && cd $dir && ln -s /public-tools/$prev/$p.npz . && test -s $p.npz"
 if test "$law" = native;then kernel=../../round557/local/1.00/evolve.cu;extra='';else kernel=../../round602/abelian/evolve.cu;extra=map.npy;fi
 scp -O $extra lane.sh long.py "$kernel" "$host:$dir/"
 mier-connect ssh "$host" -- "cd $dir && sh lane.sh $law $*"
}
send cloudml pure abelian r592 2 pure rest 0 3 pure strong 0 &
send cloudml3 mixed abelian r592 4 mixed strong 0 &
send cloudml5 mixed abelian r528 0 mixed rest 0 &
wait
