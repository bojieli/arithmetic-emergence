set -eu
for host in cloudml5 cloudml4;do
 if test "$host" = cloudml5;then jobs='3 flip w200 .04';src=r860;else jobs='0 flip l200 .04 4 flip m200 .04';src=r840;fi
 tar cf - init.py move.cu reduce.py worker.sh lane.sh trace.txt grad.txt run.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r898 && cd /public-tools/r898 && tar xkf - && ln -s ../$src/2_2.bin ../$src/mixed.npz ../$src/weak.npz . && test -r mixed.npz && prior=r884 sh lane.sh $jobs"
done
