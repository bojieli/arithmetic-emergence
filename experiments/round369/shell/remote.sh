#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/shell369.XXXXXXXX');echo "$d"
COPYFILE_DISABLE=1 tar cf - sim.cu prepare.py panel.py read.py score.py protocol.md go.sh |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && export END=1797229380 && bash go.sh"
ssh cloudml "cd '$d' && tar cf - *.txt *.json panel.log" |tar xf -
