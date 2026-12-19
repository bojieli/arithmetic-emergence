#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/finite361.XXXXXXXX')
echo "$d"
case "$d" in /tmp/finite361.????????) ;; *) exit 1;; esac
COPYFILE_DISABLE=1 tar cf - finite.md finite.cpp candidates.py finite.sh | ssh cloudml "cd $d && tar xf - 2>/dev/null"
ssh cloudml "cd $d && sh finite.sh && tar -cf - finite*.sha256 finite.txt candidates.json launch.dat" | tar xf -
