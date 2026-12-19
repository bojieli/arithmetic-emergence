set -eu
cd "$(dirname "$0")"
sh harmonic.sh
sh unpinned.sh
sh refine.sh
../../round417/relational/.venv/bin/python summary.py > summary.log
