#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
dispatch(){
  tar cf - basis.bin batch.sh run.cu -C ../../round714/matched "$3.bin" |mier-connect ssh "$1" -- "mkdir /public-tools/r717 && cd /public-tools/r717 && tar xkf - && sh batch.sh $2 $3"
}
dispatch cloudml3 "${1:-3}" d &
p=$!
dispatch cloudml4 "${2:-0}" c &
q=$!
wait "$p"
wait "$q"
