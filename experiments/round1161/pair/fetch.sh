#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - reduce.py centroid.py aperture.py remote_audit.py | mier-connect ssh cloudml2 -- 'set -eu;cd /dev/shm/r1161;tar xf -; export OPENBLAS_NUM_THREADS=1;python3 -B reduce.py plan >&2;python3 -B remote_audit.py >remote.log;python3 -B aperture.py plan >&2;python3 -B centroid.py plan >&2;sha256sum compact/*.npz >records.sha256;tar cf - records.sha256 compact remote.log axial.log rest.log pids'|tar xf -
shasum -c records.sha256
cat remote.log
