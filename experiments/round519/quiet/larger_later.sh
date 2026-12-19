set -eu
mier-connect ssh cloudml 'cd /public-tools/r519; until [ "$(wc -l <m2.log)" -ge 3 ] && [ "$(wc -l <m3.log)" -ge 3 ]; do sleep 10;done'
sh larger.sh
