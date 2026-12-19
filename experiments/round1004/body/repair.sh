set -eu
for host in cloudml3 cloudml2;do
 mier-connect ssh "$host" -- 'cd /public-tools/r1004 && test ! -e init.original && cp init.py init.original && cat >init.fix && mv init.fix init.py && sha256sum init.py' <init.py
done
mier-connect ssh cloudml3 -- 'cd /public-tools/r1004 && mv gpu4.log gpu4.failed && mv gpu5.log gpu5.failed && prior=r997 sh lane.sh 4 plus p200 .04 5 minus p200 .04'
