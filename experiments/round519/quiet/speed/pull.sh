set -eu
mier-connect ssh cloudml 'cd /public-tools/r519; tar -cf - speed_*.npz speed?.log'|tar -xf -
cat speed?.log
