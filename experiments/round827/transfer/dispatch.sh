set -eu
tar cf - paths.npz label.bin tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh cloudml3 -- 'mkdir /public-tools/r827 && cd /public-tools/r827 && tar xkf - && ln -s ../r753/weak.npz profile.npz && sh lane.sh'
