set -eu
tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh|mier-connect ssh cloudml2 -- 'mkdir /public-tools/r794 && cd /public-tools/r794 && tar xkf - && ln -s ../r764/weak.npz ../r764/mixed.npz ../r753/2_2.bin . && ln -s ../r748pure/profile.npz pure.npz && sh lane.sh 0 uniform mw200 .04 5 uniform m200 .04 6 uniform ww200 .04 1 uniform l200 .04'
