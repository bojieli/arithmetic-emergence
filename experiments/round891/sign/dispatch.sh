set -eu
tar cf - init.py trace.txt move.cu reduce.py run.sh worker.sh lane.sh |mier-connect ssh cloudml2 -- 'mkdir /public-tools/r891 && cd /public-tools/r891 && tar xkf - && ln -s ../r840/2_2.bin ../r840/weak.npz ../r840/mixed.npz . && prior=r865 sh lane.sh 4 flip l200 .04 && prior=r883 sh lane.sh 7 flip m200 .04'
