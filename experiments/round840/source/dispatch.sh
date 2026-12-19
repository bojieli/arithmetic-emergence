set -eu
send(){
 host=$1;src=$2;shift 2
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r840 && cd /public-tools/r840 && tar xkf - && ln -s ../r753/2_2.bin . && $src && test -r weak.npz && test -r mixed.npz && sh lane.sh $*"
}
send cloudml4 'ln -s ../r787mixed/profile.npz mixed.npz && ln -s ../r787weak/profile.npz weak.npz' 7 half ww200 .04 5 half mw200 .04 6 half w200 .04 &
send cloudml3 'ln -s ../r811/weak.npz ../r811/mixed.npz .' 0 full ww200 .04 2 full mw200 .04 &
send cloudml2 'ln -s ../r764/weak.npz ../r764/mixed.npz .' 0 three mw200 .04 1 three ww200 .04 2 three w200 .04 &
wait
