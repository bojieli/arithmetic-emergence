set -eu
mier-connect ssh cloudml5 -- 'mkdir /public-tools/r657'
scp -O run.cu lane.sh weak_0.bin cloudml5:/public-tools/r657/
mier-connect ssh cloudml5 -- 'cd /public-tools/r657; sh lane.sh 0 weak .025 0'
