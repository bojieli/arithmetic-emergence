#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/canonical361.XXXXXXXX')
echo "$d"
case "$d" in /tmp/canonical361.????????) ;; *) exit 1;; esac
COPYFILE_DISABLE=1 tar cf - protocol.md *.py replay.sh | ssh cloudml "cd $d && tar xf - 2>/dev/null"
ssh cloudml "cd $d && sh replay.sh && tar -cf - *.txt *.json *.sha256" | tar xf -
