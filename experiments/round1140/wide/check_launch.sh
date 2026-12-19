#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mier-connect ssh cloudml2 -- 'cd /dev/shm/r1140 && python3 -c "import glob; [print(f.split(\".\")[0],open(f,\"rb\").read(8).hex())for f in glob.glob(\"*.tmp\")+glob.glob(\"*.bin\")]"' | ../../round408/clocks/.venv/bin/python -B check_launch.py
