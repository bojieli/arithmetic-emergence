set -eu
while kill -0 145041 2>/dev/null; do sleep 5; done
bash neutral.sh
