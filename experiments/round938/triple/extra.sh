set -eu
mier-connect ssh cloudml5 -- 'cd /public-tools/r938 && prior=r928 sh lane.sh 1 pair p200 .04 2 inverse p200 .04'
