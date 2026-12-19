#!/bin/bash
# usage: super.sh <gpu> <waitpid> <q1> [q2 ...]
set -u
g=$1; wp=$2; shift 2
cd /tmp/nord409.SUyJ4dCj
while kill -0 "$wp" 2>/dev/null; do sleep 20; done
for q in "$@"; do bash runq.sh "$g" "$q"; done
