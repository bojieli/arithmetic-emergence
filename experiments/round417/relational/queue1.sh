#!/bin/bash
cd "$(dirname "$0")"
# 6 at a time
run(){ ./run_single.sh "$@" ; }
export -f run
{
for sp in 1 2; do for v in 0 0.31; do
 echo "$sp $v 3 0.25 4"; echo "$sp $v 2 0.25 4"; echo "$sp $v 1.5 0.25 4"; echo "$sp $v 2 0.125 4"; echo "$sp $v 2 0.0625 4"
 echo "$sp $v 3 0.25 2"; echo "$sp $v 2 0.25 2"; echo "$sp $v 4 0.25 2"
done; echo "$sp 0.22 2 0.25 4"; done
} | xargs -P 6 -L 1 ./run_single.sh
for sp in 1 2; do for v in 0 0.31; do echo "$sp $v 1 0.25 4"; done; done | xargs -P 2 -L 1 ./run_single.sh
echo ALLDONE
