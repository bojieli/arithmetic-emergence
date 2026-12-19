set -eu
ssh cloudml3 'mkdir -p /public-tools/r501'
(cd ../../round494/moving; tar -cf - raw*.npz) |ssh cloudml3 'cd /public-tools/r501; tar -xf -'
