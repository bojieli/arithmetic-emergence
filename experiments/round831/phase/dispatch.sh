set -eu
send(){
 host=$1;src=$2;shift 2
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r831 && cd /public-tools/r831 && tar xkf - && ln -s ../r753/2_2.bin . && $src && test -r weak.npz && test -r mixed.npz && sh lane.sh $*"
}
send cloudml4 'ln -s ../r787mixed/profile.npz mixed.npz && ln -s ../r787weak/profile.npz weak.npz' 7 phase1 ww200 .04 5 phase1 mw200 .04 6 phase2 ww200 .04 &
send cloudml3 'ln -s ../r811/weak.npz ../r811/mixed.npz .' 0 phase2 mw200 .04 2 phase3 ww200 .04 &
send cloudml2 'ln -s ../r764/weak.npz ../r764/mixed.npz .' 0 phase3 mw200 .04 1 phase4 ww200 .04 2 phase4 mw200 .04 &
wait
