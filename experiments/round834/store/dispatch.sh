set -eu
tar cf - paths.npz label.bin tour.bin 0_2.bin move.cu init.py reduce.py run.sh lane.sh worker.sh |mier-connect ssh cloudml5 -- 'mkdir /public-tools/r834 && cd /public-tools/r834 && tar xkf - && ln -s ../r764/weak.npz profile.npz && sh lane.sh'
