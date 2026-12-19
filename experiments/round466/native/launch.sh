set -eu
cat launch.py|ssh cloudml3 'cd /public-tools/r466; cat >launch.py; OPENBLAS_NUM_THREADS=1 python3 launch.py |tee launch.log'
