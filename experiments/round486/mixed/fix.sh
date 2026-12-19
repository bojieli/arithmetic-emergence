set -eu
ssh cloudml3 'cd /public-tools/r486; while [ $(wc -l <nl.log) -lt 12 ]; do sleep 5; done'
sh nonlinear.sh
