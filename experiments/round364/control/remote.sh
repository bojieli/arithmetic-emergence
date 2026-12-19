#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/control364.XXXXXXXX')
echo "$d"
COPYFILE_DISABLE=1 tar cf - protocol.md prepare.py go.sh | ssh cloudml "cd '$d'; mkdir control exterior; cd control; tar xf -"
(cd ../../round363/exterior && COPYFILE_DISABLE=1 tar cf - score.py kernel.cpp build.py) | ssh cloudml "cd '$d/exterior' && tar xf -"
ssh cloudml "cd '$d/control' && sha256sum ../exterior/* prepare.py go.sh protocol.md >inputs.sha256 && bash go.sh >log 2>&1 || { tail log; exit 1; }"
ssh cloudml "cd '$d/control' && tar cf - scores.txt log inputs.sha256" | tar xf -
bash extra.sh "$d"
