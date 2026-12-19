set -eu
mier-connect ssh cloudml 'cd /public-tools/r543; tar -cf - winner_*.npz validate?.log' | tar -xf -
cat validate?.log
