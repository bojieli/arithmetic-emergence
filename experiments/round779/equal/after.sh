set -eu
g=$1
case "$g" in 2) tag=pw;;3) tag=p;; *)exit 4;; esac
while ! grep -q DONE gpu$g.log; do sleep 20;done
exec sh worker.sh "$g" tour "${tag}240" .08
