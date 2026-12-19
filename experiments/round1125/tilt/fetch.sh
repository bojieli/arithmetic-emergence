#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mier-connect ssh cloudml3 -- 'cd /dev/shm/r1125 && { for tag in tilt2 tilt3;do echo "$tag.log";if test -f "compact/$tag.npz"; then echo compact/"$tag".npz;echo compact/"$tag"-modes.npz;fi;done;echo pids; } |tar cf - -T -'|tar xf -
tail -3 tilt2.log;tail -3 tilt3.log
