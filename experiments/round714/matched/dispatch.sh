#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
host=${1:-cloudml4}
gpu=${2:-5}
tar cf - b.bin c.bin d.bin run.cu basis.bin batch.sh |mier-connect ssh "$host" -- "mkdir /public-tools/r714 && cd /public-tools/r714 && tar xkf - && sh batch.sh $gpu"
