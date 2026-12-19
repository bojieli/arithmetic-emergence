#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/rod362.XXXXXXXX')
echo "$d"
case "$d" in /tmp/rod362.????????) ;; *) exit 1;; esac
COPYFILE_DISABLE=1 tar cf - protocol.md match.md rays.md aliases.md *.py replay.sh | ssh cloudml "cd $d && tar xf - 2>/dev/null"
ssh cloudml "cd $d && sh replay.sh && tar -cf - *.txt *.json *.sha256" | tar xf -
