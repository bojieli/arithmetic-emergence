set -eu
tar cf - volume.cu init.bin *.map lane.sh |mier-connect ssh cloudml3 -- 'mkdir /public-tools/r728 && cd /public-tools/r728 && tar xkf - && sh lane.sh 0 7280 "" 1 7281 "" 3 0 1' &
tar cf - volume.cu init.bin lane.sh |mier-connect ssh cloudml4 -- 'mkdir /public-tools/r728 && cd /public-tools/r728 && tar xkf - && sh lane.sh 7 2 ""' &
wait
