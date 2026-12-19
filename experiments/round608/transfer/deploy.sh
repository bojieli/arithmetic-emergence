set -eu
send(){
 host=$1;p=$2;law=$3;prev=$4;shift 4
 dir=/public-tools/r608/$law
 mier-connect ssh "$host" -- "mkdir -p /public-tools/r608 && mkdir $dir && cd $dir && ln -s /public-tools/$prev/$p.npz . && test -s $p.npz"
 if test "$law" = native;then kernel=../../round557/local/1.00/evolve.cu;extra='';else kernel=../../round602/abelian/evolve.cu;extra=map.npy;fi
 scp -O $extra lane.sh long.py "$kernel" "$host:$dir/"
 mier-connect ssh "$host" -- "cd $dir && sh lane.sh $law $*"
}
send cloudml pure native r592 0 pure medium 0 1 pure strong 0 &
send cloudml pure abelian r592 2 pure medium 0 3 pure strong 0 &
send cloudml3 mixed native r592 0 mixed medium 0 1 mixed strong 0 &
send cloudml3 mixed abelian r592 3 mixed medium 0 4 mixed strong 0 &
send cloudml2 weak native r592 1 weak medium 0 2 weak strong 0 &
send cloudml5 weak abelian r592 0 weak medium 0 2 weak strong 0 &
wait
