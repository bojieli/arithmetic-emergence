set -eu
for host in cloudml4 cloudml2;do
 if test "$host" = cloudml4;then prior=r898;jobs='4 -10 mw200 .04';else prior=r888;jobs='5 24 mw200 .04 6 24 ww200 .04';fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r904 && cd /public-tools/r904 && tar xkf - && ln -s ../r840/2_2.bin ../r840/weak.npz ../r840/mixed.npz . && test -r mixed.npz && prior=$prior sh lane.sh $jobs"
done
