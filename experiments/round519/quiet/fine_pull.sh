set -eu
mkdir -p fine
mier-connect ssh cloudml 'cd /public-tools/r519/fine;tar -cf - g_*.npz fine.log'|tar -xf - -C fine
