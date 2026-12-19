set -eu
for host in cloudml4 cloudml2;do
 if test "$host" = cloudml4;then jobs='5 pair l200 .04 6 inverse l200 .04 7 isolated l200 .04';else jobs='0 pair m200 .04 1 inverse m200 .04 2 isolated m200 .04';fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r892 && cd /public-tools/r892 && tar xkf - && ln -s ../r840/2_2.bin ../r840/weak.npz ../r840/mixed.npz . && prior=r875 sh lane.sh $jobs"
done
