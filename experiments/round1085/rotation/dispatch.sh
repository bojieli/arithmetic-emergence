set -eu
cmp init.py ../../round1055/rotation/init.py
for s in A B;do
 if [ "$s" = A ];then
  args="1 rest p200 .02 2 plus p200 .02 3 minus p200 .02"
  sed 's/70000-half:70001+half/229500-half:229501+half/' init.py >siteA.py
  cp ../../round1014/location/walk.npz walkA.npz
  extra='siteA.py walkA.npz'
  prep='mv siteA.py init.py && mv walkA.npz walk.npz'
 else
  args="4 rest p200 .02 5 plus p200 .02 7 minus p200 .02"
  extra='init.py walk.npz'
  prep='true'
 fi
 COPYFILE_DISABLE=1 tar chf - $extra move.cu run.sh reduce.py worker.sh lane.sh |mier-connect ssh cloudml2 -- "mkdir /dev/shm/arithmetic-r1085$s && ln -s /dev/shm/arithmetic-r1085$s /public-tools/r1085$s && cd /public-tools/r1085$s && tar xkf - && $prep && ln -s /public-tools/r969/pure.npz . && test -s pure.npz && sha256sum init.py walk.npz pure.npz && prior=unused sh lane.sh $args"
done
