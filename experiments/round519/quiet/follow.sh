set -eu
mier-connect ssh cloudml 'cd /public-tools/r519; while [ "$(wc -l <grid.log)" -lt 308 ];do sleep 3;done; wc -l grid.log'
sh choose.sh
