#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
bash interim.sh
bash slices.sh fine
bash offsets.sh fine
for host in cloudml cloudml2;do
 mier-connect ssh "$host" -- 'set -eu;cd /dev/shm/r1138;sha256sum -c frozen.sha256;date;stat -c "%n %s" *.bin;sha256sum *.bin overtone;df -h .;/usr/local/cuda/bin/cuobjdump --dump-sass overtone|sha256sum' >$host.archive
 grep 'bin 914856416' $host.archive
done
shasum -a 256 compact/*.npz *-interim.npz slices/*.npz offsets/*.npz >archive.sha256
