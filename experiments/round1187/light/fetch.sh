#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
host=$1
tag=$2
COPYFILE_DISABLE=1 tar cf - reduce.py centroid.py aperture.py energy.py audit.py|mier-connect ssh "$host" -- "set -eu;cd /dev/shm/r1187/light; export TMPDIR=\$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;tar xf -;sha256sum -c frozen.sha256 >&2;python3 reduce.py plan >&2;python3 centroid.py plan >&2;python3 aperture.py plan >&2;python3 audit.py $tag >$tag.audit;cp pids $tag.pids;sha256sum compact/*.npz >$tag.sha256;sha256sum $tag.bin evolve >$tag.raw;tar cf - compact $tag.log $tag.audit $tag.pids $tag.sha256 $tag.raw"|tar xf -
shasum -a 256 -c "$tag.sha256" >"$tag.verified"
grep 'initial ten-channel error' "$tag.audit"
test "$(grep -c '^t=' "$tag.log")" = 81
cp "$tag.raw" "$tag.archive"
