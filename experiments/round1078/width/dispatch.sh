set -eu
for h in cloudml2 cloudml5;do
 w=60;if [ "$h" = cloudml5 ];then w=200;fi
 COPYFILE_DISABLE=1 tar cf - move.cu init.py reduce.py run.sh worker.sh lane.sh|mier-connect ssh "$h" -- "mkdir /dev/shm/arithmetic-r1078 && ln -s /dev/shm/arithmetic-r1078 /public-tools/r1078 && cd /public-tools/r1078 && tar xkf - && ln -s /public-tools/r969/weak.npz /public-tools/r969/2_2.bin . && test -r weak.npz && test -r 2_2.bin && prior=unused sh lane.sh 0 $w l200 .04"
done
