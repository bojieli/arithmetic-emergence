set -eu
for host in cloudml2 cloudml4;do
 if test "$host" = cloudml2;then
  jobs='5 -10 mw200 .04 6 -10 ww200 .04'
  dir='mkdir /dev/shm/arithmetic-r924 && ln -s /dev/shm/arithmetic-r924 /public-tools/r924'
  other='prior=r905 sh lane.sh 3 48 mw200 .04 4 48 ww200 .04 7 80 mw200 .04'
 else
  jobs='4 80 ww200 .04'
  dir='mkdir /public-tools/r924'
  other='true'
 fi
 tar cf - init.py move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh "$host" -- "$dir && cd /public-tools/r924 && tar xkf - && ln -s /public-tools/r840/2_2.bin /public-tools/r840/weak.npz /public-tools/r840/mixed.npz . && test -r mixed.npz && prior=r904 sh lane.sh $jobs && $other"
done
