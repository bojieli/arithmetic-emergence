set -eu
ssh cloudml2 'cd /tmp/inertia371.60Bjx4In; while [ ! -s thalf_160_-1.json ]; do test $(date +%s) -lt 1797228960 || exit 1; sleep 10; done; test $(date +%s) -lt 1797228960'
bash remote.sh 2
